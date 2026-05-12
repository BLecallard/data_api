from flask import Blueprint, request, jsonify
from app.models.database import mongo

plants_bp = Blueprint('plants', __name__)

@plants_bp.route('/plants', methods=['POST'])
def add_plant():
    data = request.json
    result = mongo.db.plants.insert_one(data)
    return jsonify({'id': str(result.inserted_id)}), 201

@plants_bp.route('/plants', methods=['GET'])
def get_plants():
    plants = list(mongo.db.plants.find())
    for plant in plants:
        plant['_id'] = str(plant['_id'])
    return jsonify(plants), 200

@plants_bp.route('/plants/<string:plant_id>', methods=['GET'])
def get_plant(plant_id):
    plant = mongo.db.plants.find_one({'_id': plant_id})
    if plant:
        plant['_id'] = str(plant['_id'])
        return jsonify(plant), 200
    return jsonify({'error': 'Plant not found'}), 404

@plants_bp.route('/plants/<string:plant_id>', methods=['PUT'])
def update_plant(plant_id):
    data = request.json
    result = mongo.db.plants.update_one({'_id': plant_id}, {'$set': data})
    if result.modified_count:
        return jsonify({'message': 'Plant updated'}), 200
    return jsonify({'error': 'Plant not found or no changes made'}), 404

@plants_bp.route('/plants/<string:plant_id>', methods=['DELETE'])
def delete_plant(plant_id):
    result = mongo.db.plants.delete_one({'_id': plant_id})
    if result.deleted_count:
        return jsonify({'message': 'Plant deleted'}), 200
    return jsonify({'error': 'Plant not found'}), 404