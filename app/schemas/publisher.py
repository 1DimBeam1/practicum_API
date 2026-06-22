from app.extensions import ma, db
from app.models.publisher import Publisher

class PublisherSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Publisher
        load_instance = True
        sqla_session = db.session

publisher_schema = PublisherSchema()
publishers_schema = PublisherSchema(many=True)