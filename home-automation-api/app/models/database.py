from flask_pymongo import PyMongo
from dotenv import load_dotenv
import os

# Load environment variables from .env
load_dotenv()

# Initialize the PyMongo object
mongo = PyMongo()

def init_db(app):
    """
    Initialize the database with the Flask app.
    """
    # Set the MongoDB URI from the .env file
    app.config["MONGO_URI"] = os.getenv("MONGO_URI")
    mongo.init_app(app)