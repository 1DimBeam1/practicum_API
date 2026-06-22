from app.extensions import db
from app.models.associations import applications_publishers

class Publisher(db.Model):
    __tablename__ = 'publishers'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(200), nullable=False)

    applications = db.relationship('Application', secondary=applications_publishers, back_populates='publishers')

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f'<Publisher {self.id}: {self.name}>'