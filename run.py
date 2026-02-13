#!/usr/bin/env python
# run.py
"""
Standalone Recommendations Service
Run this service independently on a separate port (e.g., 5001)
"""
import os
import logging
from logging.handlers import RotatingFileHandler
from app_back import create_app
from extensions import db
from flask import jsonify, current_app
from sqlalchemy import text

# Setup logging
if not os.path.exists("logs"):
    os.mkdir("logs")

formatter = logging.Formatter(
    "[%(asctime)s] [%(levelname)s] in %(module)s: %(message)s"
)

file_handler = RotatingFileHandler("logs/recommendations.log", maxBytes=5_000_000, backupCount=5)
file_handler.setLevel(logging.INFO)
file_handler.setFormatter(formatter)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)
console_handler.setFormatter(formatter)

# Create Flask app instance
app = create_app()

app.logger.addHandler(file_handler)
app.logger.addHandler(console_handler)
app.logger.setLevel(logging.INFO)

# create tables in app context (safe: only for development)
with app.app_context():
    # Optional: only create in dev environment
    if os.environ.get("FLASK_ENV", "development") != "production":
        try:
            db.create_all()
            app.logger.info("✅ Database tables created/verified.")
        except Exception as e:
            app.logger.warning(f"⚠️ db.create_all() failed: {str(e)[:100]}")


@app.route("/")
def index():
    return {"status": "ok", "message": "🎁 Recommendations Service is Running!"}


@app.route("/health")
def health():
    return {"status": "healthy", "service": "recommendations"}


@app.route("/test-db")
def test_db():
    try:
        result = db.session.execute(text("SELECT NOW()")).scalar()
        return jsonify({
            "status": "ok",
            "database_time": str(result)
        })
    except Exception as e:
        current_app.logger.exception("test-db failed")
        try:
            db.session.rollback()
        except Exception:
            pass
        return jsonify({
            "status": "error",
            "error": str(e)
        }), 500


@app.before_request
def log_request():
    from flask import request
    app.logger.info(f"[REQUEST] {request.method} {request.path} from {request.remote_addr}")


@app.after_request
def log_response(response):
    from flask import request
    app.logger.info(f"[RESPONSE] {response.status} for {request.method} {request.path}")
    return response


@app.errorhandler(Exception)
def handle_exception(e):
    app.logger.exception("[ERROR] Unhandled Exception occurred:")
    return {"error": str(e)}, 500


if __name__ == "__main__":
    host = os.getenv("FLASK_RUN_HOST", "0.0.0.0")
    port = int(os.getenv("FLASK_RUN_PORT", 5001))  # Use different port from main app
    debug = os.getenv("FLASK_DEBUG", "False").lower() in ("true", "1", "yes")

    app.run(host=host, port=port, debug=debug)
