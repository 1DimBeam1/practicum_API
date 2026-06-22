from marshmallow import fields
from app.extensions import ma

class StatSchema(ma.Schema):
    id = fields.Raw(required=True)      
    name = fields.Str(required=True)    
    avg_price = fields.Float(allow_none=True)
    max_price = fields.Float(allow_none=True)
    min_price = fields.Float(allow_none=True)
    total_apps = fields.Int(allow_none=True)  

stat_schema = StatSchema(many=True)