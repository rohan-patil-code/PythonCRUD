from flask import Flask
from .extensions import db
from .routes.user_routes import controller


def create_app():
    app = Flask(__name__)

   

    app.config['SQLALCHEMY_DATABASE_URI']="mysql+pymysql://root:root@localhost:3306/mydb"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False

    db.init_app(app)
    app.register_blueprint(controller,url_prefix="/users")

    with app.app_context():
        db.create_all()

    return app