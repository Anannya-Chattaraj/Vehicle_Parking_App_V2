from flask_restful import Resource
from flask import jsonify, request, make_response
from Controllers.models import db, Parking_Lot, Parking_Spot, Reserve_Parking_Spot, User
from flask_security import auth_token_required, roles_required
from datetime import datetime
from flask_security import current_user

class Parking_LotAPI(Resource):
    #POST /admin/parking-lot
    @auth_token_required
    @roles_required('admin')
    def post(self):
        lot_data = request.get_json()
        location_name = lot_data.get('prime_location_name')
        address = lot_data.get('address')
        number_of_slots = lot_data.get('number_of_slots')
        price_per_hour = lot_data.get('price_per_hour')
        pincode = lot_data.get('pincode')

        if not lot_data or not location_name or not address or not number_of_slots or not price_per_hour or not pincode:
            response = {
                'message': 'Location name, address, number of slots, price per hour, and pincode are required fields.'
            }
            return make_response(jsonify(response), 400)
        
        lot = Parking_Lot.query.filter_by(prime_location_name=location_name).first()
        if lot:
            response = {
                'message': 'Parking lot with this location name already exists.'
            }
            return make_response(jsonify(response), 409)

        new_lot = Parking_Lot(prime_location_name=location_name, address=address, number_of_slots=number_of_slots, price_per_hour=price_per_hour, pincode=pincode)
        db.session.add(new_lot)
        db.session.commit()

        # Create parking spots for the new lot
        for i in range(1, int(number_of_slots) + 1):
            spot = Parking_Spot(
                lot_id=new_lot.id,
                status='A'
            )
            db.session.add(spot)
        db.session.commit()

        response = {
            'message': 'Parking lot created successfully',
            'parking_lot': {
                'id': new_lot.id,
                'prime_location_name': new_lot.prime_location_name,
                'address': new_lot.address,
                'number_of_slots': new_lot.number_of_slots,
                'price_per_hour': new_lot.price_per_hour,
                'pincode': new_lot.pincode
            }
        }
        return make_response(jsonify(response), 201)
    
    #PUT /admin/parking-lot/<int:lot_id>
    @auth_token_required
    @roles_required('admin')
    def put(self, lot_id):
        lot = Parking_Lot.query.filter_by(id=lot_id).first()
        if not lot:
            response = {
                'message': 'Parking lot not found'
            }
            return make_response(jsonify(response), 404)
        
        lot_data = request.get_json()
        location_name = lot_data.get('prime_location_name')
        address = lot_data.get('address')
        number_of_slots = lot_data.get('number_of_slots')
        price_per_hour = lot_data.get('price_per_hour')
        pincode = lot_data.get('pincode')

        if location_name:
            existing_lot = Parking_Lot.query.filter_by(prime_location_name=location_name).first()
            if existing_lot and existing_lot.id != lot.id:
                return make_response(jsonify({'message': 'Location name already exists.'}), 400)
            lot.prime_location_name = location_name
        if address:
            lot.address = address
        if number_of_slots:
            old_slots = lot.number_of_slots
            new_slots = int(number_of_slots)
            if new_slots > old_slots:
                # Add new spots
                for i in range(old_slots + 1, new_slots + 1):
                    spot = Parking_Spot(lot_id=lot.id, status='A')
                    db.session.add(spot)
                lot.number_of_slots = new_slots
            elif new_slots < old_slots:
                # Remove spots only if they are not occupied
                spots = Parking_Spot.query.filter_by(lot_id=lot.id).order_by(Parking_Spot.id.desc()).limit(old_slots - new_slots).all()
                for spot in spots:
                    if spot.status == 'O':
                        return make_response(jsonify({'message': 'Cannot reduce slots: some spots to be removed are occupied.'}), 409)
                for spot in spots:
                    db.session.delete(spot)
                lot.number_of_slots = new_slots
        if price_per_hour:
            lot.price_per_hour = price_per_hour
        if pincode:
            lot.pincode = pincode

        db.session.commit()

        response = {
            'message': 'Parking lot updated successfully',
            'parking_lot': {
                'id': lot.id,
                'prime_location_name': lot.prime_location_name,
                'address': lot.address,
                'number_of_slots': lot.number_of_slots,
                'price_per_hour': lot.price_per_hour,
                'pincode': lot.pincode
            }
        }
        return make_response(jsonify(response), 200)

    #DELETE /admin/parking-lot/<int:lot_id>
    @auth_token_required
    @roles_required('admin')
    def delete(self, lot_id):
        lot = Parking_Lot.query.filter_by(id=lot_id).first()
        if not lot:
            response = {
                'message': 'Parking lot not found'
            }
            return make_response(jsonify(response), 404)
        
        for spot in Parking_Spot.query.filter_by(lot_id=lot.id).all():
            if spot.status == 'O':
                response = {
                    'message': 'Cannot delete parking lot with occupied spots.'
                }
                return make_response(jsonify(response), 409)

        # Delete all associated spots first
        Parking_Spot.query.filter_by(lot_id=lot.id).delete()
        db.session.delete(lot)
        db.session.commit()

        response = {
            'message': 'Parking lot deleted successfully'
        }
        return make_response(jsonify(response), 200)
    
    #GET /admin/parking-lot
    @auth_token_required
    @roles_required('admin')
    def get(self):
        lots = Parking_Lot.query.all()
        lot_list = []
        for lot in lots:
            spots = Parking_Spot.query.filter_by(lot_id=lot.id).all()
            spot_details = []
            number_of_occupied_spots = 0
            for spot in spots:
                spot_info = {
                    'spot_id': spot.id,
                    'status': spot.status
                }
                if spot.status == 'O':
                    number_of_occupied_spots += 1
                spot_details.append(spot_info)
            lot_list.append({
                'id': lot.id,
                'prime_location_name': lot.prime_location_name,
                'address': lot.address,
                'number_of_slots': lot.number_of_slots,
                'price_per_hour': lot.price_per_hour,
                'pincode': lot.pincode,
                'spots': spot_details,
                'number_of_occupied_spots': number_of_occupied_spots
            })
        return make_response(jsonify(lot_list), 200)
            
class Parking_SpotAPI(Resource):
    #GET /admin/parking-spot/<int:spot_id>
    @auth_token_required
    @roles_required('admin')
    def get(self, spot_id):
        spot = Parking_Spot.query.filter_by(id=spot_id).first()
        if not spot:
            response = {
                'message': 'Parking spot not found'
            }
            return make_response(jsonify(response), 404)
        
        spot_info = {
            'spot_id': spot.id,
            'status': spot.status
        }
        if spot.status == 'O':
            reservation = Reserve_Parking_Spot.query.filter_by(spot_id=spot.id, release_timestamp=None).first()
            if reservation:
                user = User.query.get(reservation.user_id) if reservation.user_id else None
                spot_info['vehicle_number'] = reservation.vehicle_number
                spot_info['user_id'] = reservation.user_id
                spot_info['username'] = user.username if user else None
                spot_info['booking_timestamp'] = reservation.booking_timestamp.strftime('%Y-%m-%d %H:%M:%S') if reservation.booking_timestamp else None
        return make_response(jsonify(spot_info), 200)
    
    #DELETE /admin/parking-spot/<int:spot_id>
    @auth_token_required
    @roles_required('admin')   
    def delete(self, spot_id):
        spot = Parking_Spot.query.filter_by(id=spot_id).first()
        if not spot:
            response = {
                'message': 'Parking spot not found'
            }
            return make_response(jsonify(response), 404)
        
        if spot.status == 'O':
            response = {
                'message': 'Cannot delete an occupied parking spot.'
            }
            return make_response(jsonify(response), 409)
        
        lot = Parking_Lot.query.get(spot.lot_id)
        if lot and lot.number_of_slots > 0:
                lot.number_of_slots -= 1
                db.session.add(lot)
                db.session.delete(spot)
        db.session.commit()
        response = {
            'message': 'Parking spot deleted successfully and parking lot updated'
        }
        return make_response(jsonify(response), 200)

class Reservation_Parking_SpotAPI(Resource):
    #GET /admin/parking-spot/<int:spot_id>/details
    @auth_token_required
    @roles_required('admin')
    def get(self, spot_id):
        reservations = Reserve_Parking_Spot.query.filter_by(spot_id=spot_id).all()
        if not reservations:
            response = {
                'message': 'No reservations found for this parking spot'
            }
            return make_response(jsonify(response), 404)

        active_reservations = [r for r in reservations if r.release_timestamp is None]
        if len(active_reservations) > 1:
            response = {
                'error': 'Data integrity error: More than one active reservation found for this spot.'
            }
            return make_response(jsonify(response), 500)
        details = []
        if active_reservations:
            reservation = active_reservations[0]
            spot = Parking_Spot.query.filter_by(id=spot_id).first()
            lot = Parking_Lot.query.filter_by(id=spot.lot_id).first()
            release_timestamp = datetime.utcnow()
            time_duration = release_timestamp - reservation.booking_timestamp
            hours_parked = time_duration.total_seconds() / 3600
            parking_rate = lot.price_per_hour
            est_parking_cost = hours_parked * parking_rate
            details.append({
                'reservation_id': reservation.id,
                'spot_id': reservation.spot_id,
                'user_id': reservation.user_id,
                'vehicle_number': reservation.vehicle_number,
                'datetime_of_parking': reservation.booking_timestamp.strftime('%Y-%m-%d %H:%M:%S'),
                'estimated_parking_cost': est_parking_cost
            })
            return make_response(jsonify(details), 200)
        else:
            response = {
                'message': 'No active reservation found for this parking spot.'
            }
            return make_response(jsonify(response), 404)
        
class ViewUserAPI(Resource):
    #GET /admin/users
    @auth_token_required
    @roles_required('admin')
    def get(self):
        users = User.query.all()
        user_list = []
        for user in users:
            user_list.append({
                'id': user.id,
                'username': user.username,
                'email': user.email,
            })
        return make_response(jsonify(user_list), 200)
    
class SearchParking_LotAPI(Resource):
    #GET /admin/parking-lot/search?location_name=<>&pincode=<>
    @auth_token_required
    @roles_required('admin')
    def get(self):
        location_name = request.args.get('location_name')
        pincode = request.args.get('pincode')

        query = Parking_Lot.query
        if location_name:
            query = query.filter(Parking_Lot.prime_location_name.ilike(f'%{location_name}%'))
        if pincode:
            query = query.filter_by(pincode=pincode)

        lots = query.all()
        if not lots:
            response = {
                'message': 'No parking lots found matching the criteria.'
            }
            return make_response(jsonify(response), 404)

        lot_list = []
        for lot in lots:
            spots = Parking_Spot.query.filter_by(lot_id=lot.id).all()
            spot_details = []
            number_of_occupied_spots = 0
            for spot in spots:
                spot_info = {
                    'spot_id': spot.id,
                    'status': spot.status
                }
                if spot.status == 'O':
                    number_of_occupied_spots += 1
                spot_details.append(spot_info)
            lot_list.append({
                'id': lot.id,
                'prime_location_name': lot.prime_location_name,
                'address': lot.address,
                'number_of_slots': lot.number_of_slots,
                'price_per_hour': lot.price_per_hour,
                'pincode': lot.pincode,
                'spots': spot_details,
                'number_of_occupied_spots': number_of_occupied_spots
            })
        return make_response(jsonify(lot_list), 200)
    
class Parking_LotRevenueAPI(Resource):
    # GET /admin/parking-lot/revenue
    @auth_token_required
    @roles_required('admin')
    def get(self):
        lots = Parking_Lot.query.all()
        revenue_data = []
        for lot in lots:
            spots = Parking_Spot.query.filter_by(lot_id=lot.id).all()
            total_revenue = 0
            for spot in spots:
                reservations = Reserve_Parking_Spot.query.filter_by(spot_id=spot.id).all()
                for r in reservations:
                    if r.parking_cost:
                        total_revenue += r.parking_cost
            revenue_data.append({
                'lot_id': lot.id,
                'prime_location_name': lot.prime_location_name,
                'total_revenue': total_revenue
            })
        return make_response(jsonify(revenue_data), 200)
    