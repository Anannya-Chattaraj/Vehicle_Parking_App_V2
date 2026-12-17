from flask_restful import Resource
from flask import jsonify, request, make_response
from Controllers.models import db, Parking_Lot, Parking_Spot, Reserve_Parking_Spot
from flask_security import auth_token_required
from datetime import datetime
from flask_security import current_user

class SearchParkingLotAPI(Resource):
    @auth_token_required
    def post(self):
        search_data = request.get_json()
        location = search_data.get('location')

        if not search_data or not location:
            response = {
                'message': 'Location is a required field.'
            }
            return make_response(jsonify(response), 400)
        
        lots = Parking_Lot.query.filter_by(prime_location_name=location).all()
        if not lots:
            response = {
                'message': 'No parking lots found for the specified location.'
            }
            return make_response(jsonify(response), 404)

        # If lots are found, return them
        available_lots = []
        for lot in lots:
            available_spots = Parking_Spot.query.filter_by(lot_id=lot.id, status='A').count()
            if available_spots > 0:
                available_lots.append({
                    'lot_id': lot.id,
                    'address': lot.address,
                    'availability': available_spots
                })
        return make_response(jsonify(available_lots), 200)

class BookSpotAPI(Resource):
    # POST /book_spot/<int:lot_id>
    @auth_token_required
    def post(self, lot_id):
        data = request.get_json()
        vehicle_number = data.get('vehicle_number')
        if not vehicle_number:
            return make_response(jsonify({'message': 'Vehicle number is required'}), 400)
        spot = Parking_Spot.query.filter_by(lot_id=lot_id, status='A').first()
        if not spot:
            return make_response(jsonify({'message': 'No available spots'}), 404)
        
         # Mark spot as occupied
        spot.status = 'O'
        db.session.add(spot)

        # Create reservation record
        reservation = Reserve_Parking_Spot(
            user_id=current_user.id,
            spot_id=spot.id,
            booking_timestamp=datetime.utcnow(),
            release_timestamp=None,
            parking_cost=None,
            vehicle_number=vehicle_number
        )
        db.session.add(reservation)
        db.session.commit()

        return make_response(jsonify({'message': 'Spot booked', 'spot_id': spot.id}), 200)
    
    # GET /book_spot/<int:lot_id>
    @auth_token_required
    def get(self, lot_id):
        lot = Parking_Lot.query.filter_by(id=lot_id).first()
        spot = Parking_Spot.query.filter_by(lot_id=lot_id, status='A').first()
        if not spot:
            return make_response(jsonify({'message': 'No available spots'}), 404)
        
        response = {'spot_id': spot.id,
                    'lot_id': spot.lot_id,
                    'user_id': current_user.id,
                    'price_per_hour': lot.price_per_hour
                    }
        return make_response(jsonify(response), 200)

class ReleaseSpotAPI(Resource):
    # POST /release_spot/<int:spot_id>
    @auth_token_required
    def post(self, spot_id):
        spot = Parking_Spot.query.filter_by(id=spot_id).first()
        if not spot or spot.status != 'O':
            return make_response(jsonify({'message': 'Spot not found'}), 404)

        if spot.status != 'O':
            return make_response(jsonify({'message': 'Spot not occupied by user'}), 409)

        # Find the reservation
        reservation = Reserve_Parking_Spot.query.filter_by(spot_id=spot_id, user_id=current_user.id).first()
        if not reservation:
            return make_response(jsonify({'message': 'No active reservation found for this spot'}), 404)
        
        # Find parking lot
        lot = Parking_Lot.query.get(spot.lot_id)
        # calculate parking_cost
        reservation.release_timestamp = datetime.utcnow()
        time_duration = reservation.release_timestamp - reservation.booking_timestamp
        hours_parked = time_duration.total_seconds() / 3600
        parking_rate = lot.price_per_hour
        reservation.parking_cost = hours_parked * parking_rate
        
        # Update reservation record
        db.session.add(reservation)
        db.session.commit()

        # Mark spot as available
        spot.status = 'A'
        db.session.add(spot)
        db.session.commit()

        return make_response(jsonify({'message': 'Spot released'}), 200)
    
    # GET /release_spot/<int:spot_id>
    @auth_token_required
    def get(self, spot_id):
        spot = Parking_Spot.query.filter_by(id=spot_id).first()
        if not spot or spot.status != 'O':
            return make_response(jsonify({'message': 'Spot not found'}), 404)

        if spot.status != 'O':
            return make_response(jsonify({'message': 'Spot not occupied by user'}), 409)

        # Find the reservation
        reservation = Reserve_Parking_Spot.query.filter_by(spot_id=spot_id, user_id=current_user.id).first()
        if not reservation:
            return make_response(jsonify({'message': 'No active reservation found for this spot'}), 404)
        
         # Find parking lot
        lot = Parking_Lot.query.get(spot.lot_id)
        # calculate parking_cost
        release_timestamp = datetime.utcnow()
        time_duration = release_timestamp - reservation.booking_timestamp
        hours_parked = time_duration.total_seconds() / 3600
        parking_rate = lot.price_per_hour
        parking_cost = hours_parked * parking_rate
        
        response = {
            'spot_id': spot.id,
            'vehicle_number': reservation.vehicle_number,
            'booking_timestamp': reservation.booking_timestamp,
            'release_timestamp': release_timestamp,
            'estimated_parking_cost': parking_cost
        }
        return make_response(jsonify(response), 200)
    
class ViewUserBookingsAPI(Resource):
    @auth_token_required
    def get(self):
        reservations = Reserve_Parking_Spot.query.filter_by(user_id=current_user.id).order_by(Reserve_Parking_Spot.booking_timestamp.desc()).all()
        if not reservations:
            return make_response(jsonify({'message': 'No bookings found'}), 404)
        bookings_list = []
        for reservation in reservations:
            spot = Parking_Spot.query.get(reservation.spot_id)
            lot = Parking_Lot.query.get(spot.lot_id)
            bookings_list.append({
                'reservation_id': reservation.id,
                'lot_name': lot.prime_location_name,
                'spot_id': spot.id,
                'booking_timestamp': reservation.booking_timestamp,
                'release_timestamp': reservation.release_timestamp,
                'parking_cost': reservation.parking_cost,
                'vehicle_number': reservation.vehicle_number
            })
        return make_response(jsonify(bookings_list), 200)