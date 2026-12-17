from flask_restful import Resource
from flask import Flask, jsonify, request, make_response
from Controllers.setup_db import userdatastore
from Controllers.models import db
from flask_security import utils, auth_token_required


class LoginAPI(Resource):
    def post(self):
        login_creds = request.get_json()
        user_name = login_creds.get('username')
        password = login_creds.get('password')

        if not login_creds or not user_name or not password:
            response = {
                'message': 'Username and password are required fields.'
            }
            return make_response(jsonify(response), 400)

        user = userdatastore.find_user(username=user_name)

        if not user:
            response = {
                'message': 'User not found'
            }
            return make_response(jsonify(response), 404)
        
        if user:
            if not utils.verify_password(password, user.password):
                response = { 'message': 'Invalid Password. Please try again.'}
                return make_response(jsonify(response), 401)
            
            auth_token = user.get_auth_token()
            utils.login_user(user)
            response = {
                'message': 'User Logged in successfully',
                'user': {
                    'username': user.username,
                    'password': user.password,
                    'auth_token': auth_token,
                    'role': [role.name for role in user.roles]
                }
            }
            return make_response(jsonify(response), 201)
        
class LogoutAPI(Resource):
    @auth_token_required

    def post(self):
        utils.logout_user()
        response = {
            'message': 'User Logged Out Successfully'
        }
        return make_response(jsonify(response), 200)
    
class RegisterAPI(Resource):
    def post(self):
        registration_data = request.get_json()
        user_name = registration_data.get('username')
        password = registration_data.get('password')
        email = registration_data.get('email')

        if not registration_data or not user_name or not password or not email:
            response = {
                'message': 'Username, password, and email are required fields.'
            }
            return make_response(jsonify(response), 400)
        
        user = userdatastore.find_user(username=user_name)
        if user:
            response = {
                'message': 'User already exists'
            }
            return make_response(jsonify(response), 409)
        user_email = userdatastore.find_user(email=email)
        if user_email:
            response = {
                'message': 'Email already registered'
            }
            return make_response(jsonify(response), 409)
        
        if not user and not user_email:
            if len(password) < 8:
                response = {
                    'message': 'Password must be at least 8 characters long.'
                }
                return make_response(jsonify(response), 406)

            if not any(char.isdigit() for char in password):
                response = {
                    'message': 'Password must contain at least one digit.'
                }
                return make_response(jsonify(response), 406)

            if not any(char.isalpha() for char in password):
                response = {
                    'message': 'Password must contain at least one letter.'
                }
                return make_response(jsonify(response), 406)
                        
            user_role = userdatastore.find_role('user')
            
            new_user = userdatastore.create_user(
                username=user_name,
                password=utils.hash_password(password),
                email=email,
                roles=[user_role]
            )

            db.session.commit()

            response = {
                'message': 'User registered successfully',
                'user': {
                    'username': new_user.username,
                    'email': new_user.email,
                    'roles': [role.name for role in new_user.roles]
                }
            }
            return make_response(jsonify(response), 201)