import os
from datetime import timedelta


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key'
    # SECRET_KEY = 'change-this-to-something-randoms'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'mysql+pymysql://root:BEEboy2005ahbobo@localhost:3306/loan_management'
    # SQLALCHEMY_DATABASE_URI = 'postgresql://username:password@localhost/loan_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    # Session configuration
    PERMANENT_SESSION_LIFETIME = timedelta(minutes=5)  # Session expires after 30 minutes of inactivity
    SESSION_TYPE = 'filesystem'  # Store sessions on filesystem (or use 'redis' for production)
    SESSION_PERMANENT = True