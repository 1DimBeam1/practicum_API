from app.extensions import db
from app.models.associations import applications_genres, applications_publishers

class Application(db.Model):
    __tablename__ = 'applications'

    appid = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    type = db.Column(db.String(50))
    is_free = db.Column(db.Boolean, default=False)
    release_date = db.Column(db.Date)
    required_age = db.Column(db.Integer, default=0)
    short_description = db.Column(db.Text)
    supported_languages = db.Column(db.Text)
    metacritic_score = db.Column(db.Float)
    recommendations_total = db.Column(db.Integer, default=0)
    mat_initial_price = db.Column(db.Float)
    mat_final_price = db.Column(db.Float)
    mat_discount_percent = db.Column(db.Float)
    mat_currency = db.Column(db.String(10))
    mat_achievement_count = db.Column(db.Integer, default=0)

    genres = db.relationship('Genre', secondary=applications_genres, back_populates='applications')
    publishers = db.relationship('Publisher', secondary=applications_publishers, back_populates='applications')

    def __init__(self, appid, name, type=None, is_free=False, release_date=None,
                 required_age=0, short_description=None, supported_languages=None,
                 metacritic_score=None, recommendations_total=0, mat_initial_price=None,
                 mat_final_price=None, mat_discount_percent=None, mat_currency=None,
                 mat_achievement_count=0):
        self.appid = appid
        self.name = name
        self.type = type
        self.is_free = is_free
        self.release_date = release_date
        self.required_age = required_age
        self.short_description = short_description
        self.supported_languages = supported_languages
        self.metacritic_score = metacritic_score
        self.recommendations_total = recommendations_total
        self.mat_initial_price = mat_initial_price
        self.mat_final_price = mat_final_price
        self.mat_discount_percent = mat_discount_percent
        self.mat_currency = mat_currency
        self.mat_achievement_count = mat_achievement_count

    def __repr__(self):
        return f'<Application {self.appid}: {self.name}>'
