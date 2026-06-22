from app.extensions import ma, db
from app.models.application import Application
from app.schemas.genre import GenreSchema
from app.schemas.publisher import PublisherSchema

class ApplicationSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Application
        load_instance = True
        sqla_session = db.session
        include_fk = True

    
    genres = ma.Nested(GenreSchema, many=True, dump_only=True)
    publishers = ma.Nested(PublisherSchema, many=True, dump_only=True)


application_schema = ApplicationSchema()
applications_schema = ApplicationSchema(many=True)