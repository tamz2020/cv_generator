from user_app.model import user_model
from utils.db_utils import db

class skills(db.Model):
        __tablename__ = 'skills'
        
        id = db.Column(db.Integer, primary_key = True)
        user_id = db.Column(db.Integer, db.ForeignKey('users.user_id, ondelete = "cascade"'), nullable = False)
        skill = db.Column(db.String, nullable = False)
        projects = db.Column(db.String, nullable = True)
        proficiency_level = db.Column(db.String, nullable = False)
        languages_known = db.Column(db.String, nullable = False)
