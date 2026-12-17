from flask import Flask, make_response
from flask_login import login_required
from flask_restful import Api
from Controllers.config import Config
from Controllers.models import db
from Controllers.setup_db import createDatabase
from Controllers.auth_api import LoginAPI, LogoutAPI, RegisterAPI
from Controllers.user_api import SearchParkingLotAPI, BookSpotAPI, ReleaseSpotAPI, ViewUserBookingsAPI
from Controllers.admin_api import Parking_LotAPI, Parking_SpotAPI, Reservation_Parking_SpotAPI, ViewUserAPI, SearchParking_LotAPI, Parking_LotRevenueAPI
from flask_security import Security, current_user
from Controllers.setup_db import userdatastore
from flask_cors import CORS



app = Flask(__name__)
api = Api(app)
CORS(app)
app.config.from_object(Config)
db.init_app(app)
security = Security(app, userdatastore)

@app.route('/generate_csv', methods=['GET'])
@login_required
def generate_csv():
    from flask_security import current_user
    from celery_app import generate_csv
    data = generate_csv(current_user.id)
    response = make_response(data)
    print(response)
    response.headers['Content-Disposition'] = f'attachment; filename=user_{current_user.id}_reservations.csv'
    response.headers['Content-Type'] = 'text/csv'
    return response

#auth apis
api.add_resource(LoginAPI, '/Login')
api.add_resource(LogoutAPI, '/Logout')
api.add_resource(RegisterAPI, '/Register')

#user apis
api.add_resource(SearchParkingLotAPI, '/search-parking-lots')
api.add_resource(BookSpotAPI, '/book-spot/<int:lot_id>')
api.add_resource(ReleaseSpotAPI, '/release-spot/<int:spot_id>')
api.add_resource(ViewUserBookingsAPI, '/user-bookings')

#admin apis
api.add_resource(Parking_LotAPI, '/admin/parking-lot', '/admin/parking-lot/<int:lot_id>')
api.add_resource(SearchParking_LotAPI, '/admin/parking-lot/search')
api.add_resource(Parking_SpotAPI, '/admin/parking-spot/<int:spot_id>')
api.add_resource(Reservation_Parking_SpotAPI, '/admin/parking-spot/<int:spot_id>/details')
api.add_resource(ViewUserAPI, '/admin/users')
api.add_resource(Parking_LotRevenueAPI, '/admin/parking-lot/revenue')


if __name__ == "__main__":
    createDatabase()
    app.run(debug=True)