from flask import Flask
from utils.db_utils import db
from utils.db_utils import migrate
# Corrected import path based on your folder structure: user_app -> routes -> routes.py
from user_app.routes.routes import init_routes 

app = Flask(__name__)

# Configuration
app.config.from_object('config.config') 

# Initialize Database and Migrations
db.init_app(app)
migrate.init_app(app, db)

# Import models to ensure they are registered with SQLAlchemy
from model import user_model
from model import educational_qualifications
from model import working_experience
from model import skills
from model import achievements
from model import recomendation

# Initialize Routes
# This calls the function from routes.py that registers the 'user_bp' blueprint
init_routes(app)

if __name__ == '__main__':
    # Running the app on port 5003 with debug mode enabled
    app.run(debug=True, port=5003)