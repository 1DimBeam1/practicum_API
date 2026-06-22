from flask import Blueprint, jsonify
from sqlalchemy import func
from app.extensions import db
from app.models.application import Application
from app.models.genre import Genre
from app.models.publisher import Publisher
from app.schemas.aggregate import stat_schema

aggregate_bp = Blueprint('aggregate', __name__)

@aggregate_bp.route('/genre/', methods=['GET'])
def stats_by_genre():
    """Статистика по жанрам: средняя, мин, макс цена, количество приложений"""
    query = (
        db.session.query(
            Genre.id.label('id'),
            Genre.name.label('name'),
            func.avg(Application.mat_final_price).label('avg_price'),
            func.max(Application.mat_final_price).label('max_price'),
            func.min(Application.mat_final_price).label('min_price'),
            func.count(Application.appid).label('total_apps')
        )
        .select_from(Genre)
        .join(Genre.applications)
        .group_by(Genre.id, Genre.name)
    )
    results = query.all()
    stats = [{
        'id': r.id,
        'name': r.name,
        'avg_price': float(r.avg_price) if r.avg_price else None,
        'max_price': float(r.max_price) if r.max_price else None,
        'min_price': float(r.min_price) if r.min_price else None,
        'total_apps': r.total_apps
    } for r in results]
    return jsonify({"success": True, "stat": stat_schema.dump(stats)}), 200

@aggregate_bp.route('/publisher/', methods=['GET'])
def stats_by_publisher():
    """Статистика по издателям"""
    query = (
        db.session.query(
            Publisher.id.label('id'),
            Publisher.name.label('name'),
            func.avg(Application.mat_final_price).label('avg_price'),
            func.max(Application.mat_final_price).label('max_price'),
            func.min(Application.mat_final_price).label('min_price'),
            func.count(Application.appid).label('total_apps')
        )
        .select_from(Publisher)
        .join(Publisher.applications)
        .filter(Application.mat_final_price.is_not(None))
        .group_by(Publisher.id, Publisher.name)
    )
    results = query.all()
    stats = [{
        'id': r.id,
        'name': r.name,
        'avg_price': float(r.avg_price) if r.avg_price else None,
        'max_price': float(r.max_price) if r.max_price else None,
        'min_price': float(r.min_price) if r.min_price else None,
        'total_apps': r.total_apps
    } for r in results]
    return jsonify({"success": True, "stat": stat_schema.dump(stats)}), 200

@aggregate_bp.route('/year/', methods=['GET'])
def stats_by_year():
    """Статистика по году выпуска (извлекаем год из release_date)"""
    query = (
        db.session.query(
            func.extract('year', Application.release_date).label('year'),
            func.avg(Application.mat_final_price).label('avg_price'),
            func.max(Application.mat_final_price).label('max_price'),
            func.min(Application.mat_final_price).label('min_price'),
            func.count(Application.appid).label('total_apps')
        )
        .filter(Application.release_date.isnot(None))
        .group_by(func.extract('year', Application.release_date))
        .order_by('year')
    )
    results = query.all()
    stats = [{
        'id': int(r.year),
        'name': str(int(r.year)),
        'avg_price': float(r.avg_price) if r.avg_price else None,
        'max_price': float(r.max_price) if r.max_price else None,
        'min_price': float(r.min_price) if r.min_price else None,
        'total_apps': r.total_apps
    } for r in results]
    return jsonify({"success": True, "stat": stat_schema.dump(stats)}), 200