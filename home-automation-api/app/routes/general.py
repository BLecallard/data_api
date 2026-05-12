from flask import Blueprint, request, jsonify
from app.models.database import mongo

general_bp = Blueprint('general', __name__)

@general_bp.route('/find/<string:item_id>', methods=['GET'])
def get_silos_from_uuid(item_id):

    match item_id[0]:
        case "S":
            item = mongo.db.silos.find_one({'uuid': item_id})
        case "B":
            item = mongo.db.storage.find_one({'uuid': item_id})
        case _:
            return jsonify({'error': f'Collection not found for ID {item_id}'}), 404
    if item:
        item['_id'] = str(item['_id'])
        return jsonify(item), 200
    return jsonify({'error': 'Item not found'}), 404