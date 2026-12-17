from flask_security import SQLAlchemyUserDatastore, utils
from Controllers.models import User, Role, db
userdatastore = SQLAlchemyUserDatastore(db, User, Role)


def createDatabase():
    from app import app
    with app.app_context():
        db.create_all()
        user_role = userdatastore.find_or_create_role(name='user', description='Regular user role - needs to register/login, can reserve parking spots')
        admin_role = userdatastore.find_or_create_role(name='admin', description='Administrator role - can create/edit/delete parking lot, can view the status of all available parking spots, can view users')


        if not userdatastore.find_user(username='superuser'):
            userdatastore.create_user(username='superuser', password=utils.hash_password('super_user_password'), roles=[admin_role], email = 'superuser_admin@gmail.com')

        db.session.commit()
        print("Database created with initial roles and users.")