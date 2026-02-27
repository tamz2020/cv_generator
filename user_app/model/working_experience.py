from user_app.model import user_model
from datetime import datetime
from utils.db_utils import db

class work_experience(db.Model):
    __tablename__ = 'working_experience'
    
    experience_id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id, ondelete = "cascade"'), nullable = False)
    company_name = db.Column(db.String, nullable = False)
    post = db.Column(db.String, nullable = False)
    joining_date = db.Column(db.DateTime, nullable = False)
    ending_date = db.Column(db.DateTime, nullable = True)
    years_of_experience = db.Column(db.Integer, nullable = True)
