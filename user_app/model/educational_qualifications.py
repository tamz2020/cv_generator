from utils.db_utils import db
from datetime import datetime
from user_app.model import user_model

class qualification(db.Model):
        __tablename__ = 'educational_qualification'
        
        education_id = db.Column(db.Integer, primary_key = True)
        user_id = db.Column(db.Integer, db.ForeignKey('users.user_id, ondelete = "cascade'), nullable = False)
degree = db.Column(db.String, nullable = False)
institution = db.Column(db.String, nullable = False)
year = db.Column(db.Integer, nullable = False)
