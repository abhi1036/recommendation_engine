# routes/__init__.py
from .recommendations import recommendations_bp
from .interactions import interactions_bp
from .trending import trending_bp

__all__ = ['recommendations_bp', 'interactions_bp', 'trending_bp']
