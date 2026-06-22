class Config:
    DEBUG = False
    TESTING = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///structure.db"

class DevelopmentConfig(Config):
    JSON_AS_ASCII = False
    DEBUG = True