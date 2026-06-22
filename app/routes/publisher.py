from flask import Blueprint, jsonify, request
from app.models.publisher import Publisher
from app.extensions import db, auth
from app.schemas.publisher import publisher_schema, publishers_schema
from marshmallow import ValidationError

publisher_bp = Blueprint('publishers', __name__)

@publisher_bp.route('/', methods=['GET'])
def get_publishers():
    publishers = Publisher.query.all()
    return jsonify({"success": True, "publishers": publishers_schema.dump(publishers)}), 200

@publisher_bp.route('/<int:id>', methods=['GET'])
def get_publisher(id):
    publisher = Publisher.query.get(id)
    if not publisher:
        return jsonify({"success": False, "error": "Publisher not found"}), 404
    return jsonify({"success": True, "publisher": publisher_schema.dump(publisher)}), 200

@publisher_bp.route('/', methods=['POST'])
@auth.login_required
def create_publisher():
    try:
        data = request.get_json()
        publisher = publisher_schema.load(data, session=db.session)
        db.session.commit()
        return jsonify({"success": True, "publisher": publisher_schema.dump(publisher)}), 201
    except ValidationError as err:
        db.session.rollback()
        return jsonify({"success": False, "errors": err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@publisher_bp.route('/<int:id>', methods=['PUT'])
@auth.login_required
def update_publisher(id):
    try:
        publisher = Publisher.query.get(id)
        if not publisher:
            return jsonify({"success": False, "error": "Publisher not found"}), 404
        data = request.get_json()
        publisher_schema.load(data, session=db.session, instance=publisher, partial=True)
        db.session.commit()
        return jsonify({"success": True, "publisher": publisher_schema.dump(publisher)}), 200
    except ValidationError as err:
        db.session.rollback()
        return jsonify({"success": False, "errors": err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@publisher_bp.route('/<int:id>', methods=['DELETE'])
@auth.login_required
def delete_publisher(id):
    try:
        publisher = Publisher.query.get(id)
        if not publisher:
            return jsonify({"success": False, "error": "Publisher not found"}), 404
        db.session.delete(publisher)
        db.session.commit()
        return jsonify({"success": True, "message": f"Publisher {id} deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500