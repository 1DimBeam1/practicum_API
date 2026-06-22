from app.extensions import db
from app.models.associations import applications_genres

class Genre(db.Model):
    __tablename__ = 'genres'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)

    applications = db.relationship('Application', secondary=applications_genres, back_populates='genres')

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f'<Genre {self.id}: {self.name}>'