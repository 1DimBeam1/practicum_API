from app.extensions import ma, db
from app.models.genre import Genre

class GenreSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Genre
        load_instance = True
        sqla_session = db.session

genre_schema = GenreSchema()
genres_schema = GenreSchema(many=True)