from flask import Flask, jsonify
from app.models.database import init_db, mongo
from app.routes import storage, silos, plants, requests,general
import debugpy

# Enable debugpy and listen on port 5678
debugpy.listen(("0.0.0.0", 5678))
print("Waiting for debugger to attach...", flush=True)
debugpy.wait_for_client()  # Execution will pause here until a debugger is attached

app = Flask(__name__)

# Initialize the database
init_db(app)


#Test connection to MongoDB
print("Testing connection to database",flush=True)
try:
    mongo.cx.admin.command('ping')
    print("MongoDB connection is successful", flush=True)
except Exception as e:
    print(f"Failed to connect to MongoDB: {str(e)}", flush=True)

# Register routes
app.register_blueprint(storage.storage_bp)
app.register_blueprint(silos.silos_bp)
app.register_blueprint(plants.plants_bp)
app.register_blueprint(requests.requests_bp)
app.register_blueprint(general.general_bp)

@app.route('/test-db-connection', methods=['GET'])
def test_db_connection():
    """
    Test the connection to MongoDB.
    """
    try:
        # Attempt to ping the MongoDB server
        mongo.cx.admin.command('ping')  # `mongo.cx` is the PyMongo client object
        return jsonify({"message": "MongoDB connection is successful"}), 200
    except Exception as e:
        return jsonify({"error": f"Failed to connect to MongoDB: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)