from flask import Blueprint
from user_app.controller.user_info_controller import User_info

# Create a blueprint for user-related routes
user_bp = Blueprint('user_bp', __name__)

# Route to save user info and generate a resume
# Method: POST
# Payload: JSON containing user details, job_title, etc.
user_bp.route('/generate-resume', methods=['POST'])(User_info.save_and_generate_resume)

def init_routes(app):
    app.register_blueprint(user_bp, url_prefix='/api')