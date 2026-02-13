# services/cache.py
"""
In-memory caching for vendors and user interactions
"""

# User interactions cache: {user_id: {"interactions": [...]}}
user_interactions_cache = {}

# Vendors cache: {vendor_id: {vendor_data}}
vendors_cache = {}
