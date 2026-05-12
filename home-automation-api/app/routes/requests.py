from flask import Blueprint, request, jsonify
from app.models.database import mongo

requests_bp = Blueprint('requests', __name__)

@requests_bp.route('/requests', methods=['POST'])
def create_request():
    data = request.json
    mongo.db.requests.insert_one(data)
    return jsonify(data.to_dict()), 201

@requests_bp.route('/requests', methods=['GET'])
def get_requests():
    requests = list(mongo.db.requests.find())
    return jsonify(requests), 200

@requests_bp.route('/requests/<request_id>', methods=['GET'])
def get_request(request_id):
    request_data = mongo.db.requests.find_one({"_id": request_id})
    if request_data:
        return jsonify(request_data), 200
    return jsonify({"error": "Request not found"}), 404

@requests_bp.route('/requests/<request_id>', methods=['PUT'])
def update_request(request_id):
    data = request.json
    result = mongo.db.requests.update_one({"_id": request_id}, {"$set": data})
    if result.modified_count:
        return jsonify({"message": "Request updated"}), 200
    return jsonify({"error": "Request not found or no changes made"}), 404

@requests_bp.route('/requests/<request_id>', methods=['DELETE'])
def delete_request(request_id):
    result = mongo.db.requests.delete_one({"_id": request_id})
    if result.deleted_count:
        return jsonify({"message": "Request deleted"}), 200
    return jsonify({"error": "Request not found"}), 404