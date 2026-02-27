from utils.db_utils import db
from datetime import datetime

class users(db.Model):
    __tablename__ = 'users'
    
    user_id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String, nullable=False)
    last_name = db.Column(db.String, nullable=False)
    phone_number = db.Column(db.String, nullable=False)  # Changed to String to preserve leading zeros
    address = db.Column(db.String, nullable=False)
    email_id = db.Column(db.String, unique=True, nullable=False)
    social_media_profile = db.Column(db.String, nullable=True)
    age = db.Column(db.Integer, nullable=False)
    

    def __repr__(self):
        return f'<User {self.first_name} {self.last_name}>'