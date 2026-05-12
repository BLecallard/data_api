from flask import Blueprint, request, jsonify
from app.models.database import mongo
from app.helper import generate_id
from pymongo import ReturnDocument


silos_bp = Blueprint('silos', __name__)

@silos_bp.route('/silos', methods=['GET'])
def get_silos():
    silos = list(mongo.db.silos.find())
    return jsonify(silos), 200

@silos_bp.route('/silos/next_id', methods=['GET'])
def get_silos_next_id():
    counter = mongo.db.counters.find_one_and_update(
    {"name": "silo_counter"},
    {"$inc": {"seq": 1}},
    upsert=True,
    return_document=ReturnDocument.AFTER
    )

    seq = counter["seq"]

    short_id = generate_id(seq,"S")
    return jsonify(short_id), 200

@silos_bp.route('/silos/<string:silo_id>', methods=['GET'])
def get_silos_from_uuid(silo_id):
    silo = mongo.db.silos.find_one({'uuid': silo_id})
    if silo:
        silo['_id'] = str(silo['_id'])
        return jsonify(silo), 200
    return jsonify({'error': 'Silo not found'}), 404

@silos_bp.route('/silos', methods=['POST'])
def add_silo():
    data = request.json
    result = mongo.db.silos.insert_one(data)
    return jsonify({'id': str(result.inserted_id)}), 201

@silos_bp.route('/silos/<silo_id>', methods=['PUT'])
def update_silo(silo_id):

    data = request.json
    result = mongo.db.silos.update_one({'_id': silo_id}, {'$set': data})
    if result.matched_count == 0:
        return jsonify({'error': 'Silo not found'}), 404
    return jsonify({'message': 'Silo updated'}), 200

@silos_bp.route('/silos/<silo_id>', methods=['DELETE'])
def delete_silo(silo_id):
    result = mongo.db.silos.delete_one({'_id': silo_id})
    if result.deleted_count == 0:
        return jsonify({'error': 'Silo not found'}), 404
    return jsonify({'message': 'Silo deleted'}), 200