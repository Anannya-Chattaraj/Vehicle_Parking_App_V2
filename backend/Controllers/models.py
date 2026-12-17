from flask_security import UserMixin, RoleMixin
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Enum

db = SQLAlchemy()


class User(db.Model, UserMixin):
    __tablename__ = 'user'
    id = db.Column(db.Integer(), primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    active = db.Column(db.Boolean(), default=True)
    email = db.Column(db.String(255), unique=True, nullable=False)

    fs_uniquifier = db.Column(db.String(255), unique=True, nullable=False)
    fs_token_uniquifier = db.Column(db.String(255), unique=True, nullable=True)

    roles = db.relationship("Role", secondary="user_role", backref=db.backref("users", lazy="dynamic"))

    def __repr__(self):
        return f'<User username={self.username}>'
    
class Role(db.Model, RoleMixin):
    __tablename__ = 'role'
    id = db.Column(db.Integer(), primary_key=True)
    name = db.Column(db.String(150), unique=True, nullable=False)
    description = db.Column(db.String(255))

    def __repr__(self):
        return f'<Role name={self.name}>'   
    
class UserRoles(db.Model):
    __tablename__ = 'user_role'
    id = db.Column(db.Integer(), primary_key=True)
    user_id = db.Column(db.Integer(), db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer(), db.ForeignKey('role.id'))

    def __repr__(self):
        return f'<UserRoles user_id={self.user_id}, role_id={self.role_id}>'
    
class Parking_Lot(db.Model):
    __tablename__ = 'parking_lot'
    id = db.Column(db.Integer(), primary_key=True)
    prime_location_name = db.Column(db.String(150), unique=True, nullable=False)
    number_of_slots = db.Column(db.Integer(), nullable=False)
    price_per_hour = db.Column(db.Float(), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    pincode = db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f'<Parking_Lot prime_location_name={self.prime_location_name}>'
    
class Parking_Spot(db.Model):
    __tablename__ = 'parking_spot'
    id = db.Column(db.Integer(), primary_key=True)
    lot_id = db.Column(db.Integer(), db.ForeignKey('parking_lot.id'))
    status = db.Column(Enum('A', 'O', name='status_enum'), nullable=False, default='A')

class Reserve_Parking_Spot(db.Model):
    __tablename__ = 'reserve_parking_spot'
    id = db.Column(db.Integer(), primary_key=True)
    user_id = db.Column(db.Integer(), db.ForeignKey('user.id'))
    spot_id = db.Column(db.Integer(), db.ForeignKey('parking_spot.id'))
    booking_timestamp = db.Column(db.DateTime(), nullable=False)
    release_timestamp = db.Column(db.DateTime(), nullable=True)
    parking_cost = db.Column(db.Float(), nullable=True)
    vehicle_number = db.Column(db.String(20), nullable=False)