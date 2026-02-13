# models/user.py
from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.orm import relationship
from extensions import db

class User(db.Model):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String)
    password = Column(String)
    phone = Column(String)
    role = Column(String)
    wedding_venue = Column(String)
    city = Column(String)
    created_at = Column(DateTime)

    interactions = relationship("UserInteraction", back_populates="user")

    # Safe property for meta field
    @property
    def meta(self):
        return getattr(self, "_meta_cache", None)

    @meta.setter
    def meta(self, value):
        setattr(self, "_meta_cache", value)
