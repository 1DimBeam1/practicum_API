from app.extensions import db

applications_genres = db.Table(
    'applications_genres',
    db.Column('appid', db.Integer, db.ForeignKey('applications.appid'), primary_key=True),
    db.Column('genre_id', db.Integer, db.ForeignKey('genres.id'), primary_key=True)
)

applications_publishers = db.Table(
    'applications_publishers',
    db.Column('appid', db.Integer, db.ForeignKey('applications.appid'), primary_key=True),
    db.Column('publisher_id', db.Integer, db.ForeignKey('publishers.id'), primary_key=True)
)