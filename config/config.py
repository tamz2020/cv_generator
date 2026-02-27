class Config(object):
        
        secret_key = 'my-secret-key-here'
        SQLALCHEMY_DATABASE_URI = 'mysql + pymysql://root:password@localhost/cv_generator_app_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    