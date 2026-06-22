from flask import Flask
from .extensions import db
from .config import DevelopmentConfig
from app.routes import application, genre, publisher, aggregate

def create_app():
    app = Flask(__name__)
    app.config.from_object(DevelopmentConfig)

    db.init_app(app)
    

    app.register_blueprint(application.app_bp, url_prefix="/api/v1/applications")
    app.register_blueprint(genre.genre_bp, url_prefix="/api/v1/genres")
    app.register_blueprint(publisher.publisher_bp, url_prefix="/api/v1/publishers")
    app.register_blueprint(aggregate.aggregate_bp, url_prefix="/api/v1/aggregate")

    return app