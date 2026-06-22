from flask import Blueprint, jsonify, request
from app.models.application import Application
from app.models.genre import Genre
from app.models.publisher import Publisher
from app.extensions import db, auth
from app.schemas.application import application_schema, applications_schema
from marshmallow import ValidationError

app_bp = Blueprint('applications', __name__)

@app_bp.route('/', methods=['GET'])
def get_applications():
    """Получить все приложения"""
    applications = Application.query.all()
    return jsonify({
        "success": True,
        "applications": applications_schema.dump(applications)
    }), 200

@app_bp.route('/<int:appid>', methods=['GET'])
def get_application(appid):
    """Получить одно приложение по id"""
    app = Application.query.get(appid)
    if not app:
        return jsonify({"success": False, "error": "Application not found"}), 404
    return jsonify({
        "success": True,
        "application": application_schema.dump(app)
    }), 200

@app_bp.route('/', methods=['POST'])
@auth.login_required
def create_application():
    """Создать новое приложение (без связей жанров/издателей)"""
    try:
        data = request.get_json()
        app_obj = application_schema.load(data, session=db.session)
        db.session.add(app_obj)
        db.session.commit()
        return jsonify({
            "success": True,
            "application": application_schema.dump(app_obj)
        }), 201
    except ValidationError as err:
        db.session.rollback()
        return jsonify({"success": False, "errors": err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@app_bp.route('/<int:appid>', methods=['PUT'])
@auth.login_required
def update_application(appid):
    """Обновить приложение"""
    try:
        app_obj = Application.query.get(appid)
        if not app_obj:
            return jsonify({"success": False, "error": "Application not found"}), 404

        data = request.get_json()
        application_schema.load(data, session=db.session, instance=app_obj, partial=True)
        db.session.commit()
        return jsonify({
            "success": True,
            "application": application_schema.dump(app_obj)
        }), 200
    except ValidationError as err:
        db.session.rollback()
        return jsonify({"success": False, "errors": err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@app_bp.route('/<int:appid>', methods=['DELETE'])
@auth.login_required
def delete_application(appid):
    """Удалить приложение"""
    try:
        app_obj = Application.query.get(appid)
        if not app_obj:
            return jsonify({"success": False, "error": "Application not found"}), 404
        db.session.delete(app_obj)
        db.session.commit()
        return jsonify({"success": True, "message": f"Application {appid} deleted"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@app_bp.route('/<int:appid>/genres/', methods=['POST'])
@auth.login_required
def add_genre_to_application(appid):
    """Добавить жанр к приложению"""
    try:
        app_obj = Application.query.get(appid)
        if not app_obj:
            return jsonify({"success": False, "error": "Application not found"}), 404

        data = request.get_json()
        genre_id = data.get('genre_id')
        if not genre_id:
            return jsonify({"success": False, "error": "genre_id required"}), 400

        genre = Genre.query.get(genre_id)
        if not genre:
            return jsonify({"success": False, "error": "Genre not found"}), 404

        if genre not in app_obj.genres:
            app_obj.genres.append(genre)
            db.session.commit()
        return jsonify({"success": True, "message": "Genre added"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@app_bp.route('/<int:appid>/genres/<int:genre_id>', methods=['DELETE'])
@auth.login_required
def remove_genre_from_application(appid, genre_id):
    """Удалить жанр из приложения"""
    try:
        app_obj = Application.query.get(appid)
        if not app_obj:
            return jsonify({"success": False, "error": "Application not found"}), 404

        genre = Genre.query.get(genre_id)
        if not genre:
            return jsonify({"success": False, "error": "Genre not found"}), 404

        if genre in app_obj.genres:
            app_obj.genres.remove(genre)
            db.session.commit()
        return jsonify({"success": True, "message": "Genre removed"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@app_bp.route('/<int:appid>/publishers/', methods=['POST'])
@auth.login_required
def add_publisher_to_application(appid):
    try:
        app_obj = Application.query.get(appid)
        if not app_obj:
            return jsonify({"success": False, "error": "Application not found"}), 404
        data = request.get_json()
        publisher_id = data.get('publisher_id')
        if not publisher_id:
            return jsonify({"success": False, "error": "publisher_id required"}), 400
        publisher = Publisher.query.get(publisher_id)
        if not publisher:
            return jsonify({"success": False, "error": "Publisher not found"}), 404
        if publisher not in app_obj.publishers:
            app_obj.publishers.append(publisher)
            db.session.commit()
        return jsonify({"success": True, "message": "Publisher added"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500

@app_bp.route('/<int:appid>/publishers/<int:publisher_id>', methods=['DELETE'])
@auth.login_required
def remove_publisher_from_application(appid, publisher_id):
    try:
        app_obj = Application.query.get(appid)
        if not app_obj:
            return jsonify({"success": False, "error": "Application not found"}), 404
        publisher = Publisher.query.get(publisher_id)
        if not publisher:
            return jsonify({"success": False, "error": "Publisher not found"}), 404
        if publisher in app_obj.publishers:
            app_obj.publishers.remove(publisher)
            db.session.commit()
        return jsonify({"success": True, "message": "Publisher removed"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"success": False, "error": str(e)}), 500