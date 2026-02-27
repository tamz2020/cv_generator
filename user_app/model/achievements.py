from user_app.model import user_model
from utils.db_utils import db

class achievements(db.Model):
        __tablename__ = 'achievements'
        
        achievement_id = db.Column(db.Integer, primary_key = True)
        user_id = db.Column(db.Integer, db.ForeignKey('users.user_id, ondelete = "cascade'), nullable = False)
        title = db.Column(db.String, nullable = False)
        description = db.Column(db.String, nullable = True)
        