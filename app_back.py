# app_back.py
import os
from flask import Flask
from extensions import db
from config import DATABASE_URL


def create_app():
    app = Flask(__name__)

    # minimal Flask-SQLAlchemy config using existing DATABASE_URL
    app.config['SQLALCHEMY_DATABASE_URI'] = DATABASE_URL
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # recommended

    # initialize extensions
    db.init_app(app)

    # Import models BEFORE registering blueprints to ensure ORM relationships are properly configured
    from models.user import User
    from models.vendor import Vendor, VendorType, VendorSubcategory, VendorSubcategoryData
    from models.interaction import UserInteraction

    # register blueprints / other init here
    from routes.recommendations import recommendations_bp
    from routes.interactions import interactions_bp
    from routes.trending import trending_bp
    
    app.register_blueprint(recommendations_bp)
    app.register_blueprint(interactions_bp)
    app.register_blueprint(trending_bp)

    @app.teardown_appcontext
    def shutdown_session(exception=None):
        try:
            db.session.remove()
        except Exception:
            app.logger.exception("Error removing DB session in teardown")

    return app
