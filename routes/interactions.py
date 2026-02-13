# routes/interactions.py
from flask import Blueprint, request, jsonify, current_app
from datetime import datetime
from extensions import db
from models.interaction import UserInteraction

interactions_bp = Blueprint("interactions", __name__, url_prefix="/api/recommendations")


@interactions_bp.route("/interact", methods=["POST"])
def interact():
    """
    Log user interaction with vendors
    Supported interaction types: "click", "wishlist"
    """
    try:
        data = request.get_json(silent=True)
        
        if not data:
            return jsonify({"error": "No JSON data provided"}), 400
        
        user_id = data.get("user_id")
        vendor_id = data.get("vendor_id")
        vendor_subcategory_data_id = data.get("vendor_subcategory_data_id")
        action = data.get("action")
        value = data.get("value", {})
        
        if not all([user_id, action, vendor_subcategory_data_id]):
            return jsonify({
                "error": "Missing required fields: user_id, action, vendor_subcategory_data_id"
            }), 400
        
        # Create interaction record
        interaction = UserInteraction(
            user_id=user_id,
            vendor_id=vendor_id,
            vendor_subcategory_data_id=vendor_subcategory_data_id,
            action=action,
            value=value
        )
        
        db.session.add(interaction)
        db.session.commit()
        
        current_app.logger.info(f"Interaction logged: user={user_id}, action={action}, vendor_subcat={vendor_subcategory_data_id}")
        
        return jsonify({
            "status": "success",
            "interaction_id": interaction.id,
            "timestamp": interaction.created_at.isoformat() if interaction.created_at else None
        }), 201
    
    except Exception as e:
        db.session.rollback()
        current_app.logger.exception("Error in /interact endpoint")
        return jsonify({"error": str(e)}), 500
