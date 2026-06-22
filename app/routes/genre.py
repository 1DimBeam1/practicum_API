from flask import Blueprint, jsonify, request
from app.models.genre import Genre
from app.extensions import db, auth
from app.schemas.genre import genre_schema, genres_schema
from marshmallow import ValidationError

genre_bp = Blueprint('genres', __name__)

@genre_bp.route('/', methods=['GET'])
def get_genres():
    genres = Genre.query.all()
    return jsonify({"success": True, "genres": genres_schema.dump(genres)}), 200

@genre_bp.route('/<int:id>', methods=['GET'])
def get_genre(id):
    genre = Genre.query.get(id)
    if not genre:
        return jsonify({"success": False, "error": "Genre not found"}), 404
    return jsonify({"success": True, "genre": genre_schema.dump(genre)}), 200

@genre_bp.route('/', methods=['POST'])
@auth.login_required
def create_genre():
    try:
        data = request.get_json()
        genre = genre_schema.load(data, session=db.session)
        db.session.commit()
        return jsonify({"success": True, "genre": genre_schema.dump(genre)}), 201
    except ValidationError as err:
        db.session.rollback()
        return jsonify({"success": False, "errors": err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@genre_bp.route('/<int:id>', methods=['PUT'])
@auth.login_required
def update_genre(id):
    try:
        genre = Genre.query.get(id)
        if not genre:
            return jsonify({"success": False, "error": "Genre not found"}), 404
        data = request.get_json()
        genre_schema.load(data, session=db.session, instance=genre, partial=True)
        db.session.commit()
        return jsonify({"success": True, "genre": genre_schema.dump(genre)}), 200
    except ValidationError as err:
        db.session.rollback()
        return jsonify({"success": False, "errors": err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@genre_bp.route('/<int:id>', methods=['DELETE'])
@auth.login_required
def delete_genre(id):
    try:
        genre = Genre.query.get(id)
        if not genre:
            return jsonify({"success": False, "error": "Genre not found"}), 404
        db.session.delete(genre)
        db.session.commit()
        return jsonify({"success": True, "message": f"Genre {id} deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500