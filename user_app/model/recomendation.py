from user_app.model import user_model
from utils.db_utils import db

class recomendation(db.Model):
        __tablename__ = 'recomendation'

        rec_id = db.Column(db.Integer, primary_key = True)
        user_id = db.Column(db.Integer, db.ForeignKey('users.user_id, ondelete = "cascade"'), nullable = False)
        recommender_name = db.Column(db.String, nullable = True)
rec_text = db.Column(db.String, nullable = True)
