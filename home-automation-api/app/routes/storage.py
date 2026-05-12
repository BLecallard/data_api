from flask import Blueprint, request, jsonify
from app.models.database import mongo

storage_bp = Blueprint('storage', __name__)

@storage_bp.route('/storage', methods=['POST'])
def add_item():
    data = request.json
    result = mongo.db.storage.insert_one(data)
    return jsonify({'id': str(result.inserted_id)}), 201

@storage_bp.route('/storage/<uuid>', methods=['GET'])
def get_item(uuid):
    item = mongo.db.storage.find_one({'uuid': uuid})
    if item:
        return jsonify(item), 200
    return jsonify({'error': 'Item not found'}), 404

@storage_bp.route('/storage/<uuid>', methods=['PUT'])
def update_item(uuid):
    data = request.json
    result = mongo.db.storage.update_one({'uuid': uuid}, {'$set': data})
    if result.modified_count:
        return jsonify({'message': 'Item updated'}), 200
    return jsonify({'error': 'Item not found or no changes made'}), 404

@storage_bp.route('/storage/<uuid>', methods=['DELETE'])
def delete_item(uuid):
    result = mongo.db.storage.delete_one({'uuid': uuid})
    if result.deleted_count:
        return jsonify({'message': 'Item deleted'}), 200
    return jsonify({'error': 'Item not found'}), 404