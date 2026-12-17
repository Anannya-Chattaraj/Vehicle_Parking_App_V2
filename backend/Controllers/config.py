class Config():
    SQLALCHEMY_DATABASE_URI = 'sqlite:///database.db'
    SECURITY_PASSWORD_SALT = 'Database_Salt'
    SECRET_KEY = 'Database_Secret_Key'
    SECURITY_JOIN_USER_ROLES = True,
    SECURITY_PASSWORD_SINGLE_HASH = False,
    WTF_CSRF_ENABLED = False
    SECURITY_CSRF_PROTECT = False