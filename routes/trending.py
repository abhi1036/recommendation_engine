# routes/trending.py
from flask import Blueprint, jsonify, current_app
from datetime import datetime, timedelta
from models.vendor import VendorSubcategoryData

trending_bp = Blueprint("trending", __name__, url_prefix="/api/recommendations")


@trending_bp.route("/trending", methods=["GET"])
def get_trending():
    """
    Get trending vendors across platform
    """
    try:
        # TODO: Implement trending logic based on recent interactions
        
        return jsonify({
            "status": "ok",
            "trending_vendors": [],
            "timestamp": datetime.utcnow().isoformat()
        })
    
    except Exception as e:
        current_app.logger.exception("Error in /trending endpoint")
        return jsonify({"error": str(e)}), 500
