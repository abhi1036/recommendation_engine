# services/vendor_categories.py
"""
Vendor category definitions and mappings
"""

class VendorCategories:
    CATEGORIES = {
        "venue": {
            "display_name": "Wedding Venues",
            "icon": "🏛️",
            "items": []
        },
        "catering": {
            "display_name": "Catering",
            "icon": "🍽️",
            "items": []
        },
        "decor": {
            "display_name": "Decor & Flowers",
            "icon": "🌸",
            "items": []
        },
        "photography": {
            "display_name": "Photography & Videography",
            "icon": "📸",
            "items": []
        },
        "music": {
            "display_name": "Music & Entertainment",
            "icon": "🎵",
            "items": []
        },
        "makeup": {
            "display_name": "Makeup & Beauty",
            "icon": "💄",
            "items": []
        },
        "fashion": {
            "display_name": "Fashion & Apparel",
            "icon": "👗",
            "items": []
        },
        "other": {
            "display_name": "Other Services",
            "icon": "⭐",
            "items": []
        }
    }
    
    TYPE_MAP = {
        "venue": "venue",
        "catering": "catering",
        "decor": "decor",
        "photography": "photography",
        "videography": "photography",
        "music": "music",
        "entertainment": "music",
        "makeup": "makeup",
        "beauty": "makeup",
        "fashion": "fashion",
        "apparel": "fashion",
        "clothing": "fashion"
    }
