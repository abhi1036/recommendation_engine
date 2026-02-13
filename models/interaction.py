# models/interaction.py
from extensions import db
from sqlalchemy import Column, Integer, ForeignKey, String, DateTime
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship


class UserInteraction(db.Model):
    __tablename__ = "user_interactions"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=True)
    vendor_subcategory_data_id = Column(Integer, ForeignKey("vendor_subcategory_data.id"), nullable=False)
    action = Column(String, nullable=False)
    value = Column(JSONB, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    user = relationship("User", back_populates="interactions")
    vendor_subcategory_data = relationship("VendorSubcategoryData")
    vendor = relationship("Vendor", back_populates="interactions")

    def __repr__(self):
        return f"<UI user={self.user_id} subcat={self.vendor_subcategory_data_id} action={self.action}>"
