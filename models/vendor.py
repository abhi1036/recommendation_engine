# models/vendor.py
from extensions import db
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import relationship


class VendorType(db.Model):
    __tablename__ = "vendor_type"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)

    vendors = relationship("Vendor", back_populates="vendor_type")
    subcategories = relationship("VendorSubcategory", back_populates="vendor_type")

    def __repr__(self):
        return f"<VendorType {self.id} {self.name}>"


class Vendor(db.Model):
    __tablename__ = "vendors"
    id = Column(Integer, primary_key=True)
    businessName = Column(Text, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    city = Column(Text, nullable=False)
    vendor_type_id = Column(Integer, ForeignKey("vendor_type.id"), nullable=False)

    vendor_type = relationship("VendorType", back_populates="vendors")
    subcategory_data = relationship("VendorSubcategoryData", back_populates="vendor")
    interactions = relationship("UserInteraction", back_populates="vendor")

    def __repr__(self):
        return f"<Vendor {self.id} {self.businessName}>"


class VendorSubcategory(db.Model):
    __tablename__ = "vendor_subcategories"
    id = Column(Integer, primary_key=True)
    vendor_type_id = Column(Integer, ForeignKey("vendor_type.id"), nullable=False)
    name = Column(String, nullable=False)

    vendor_type = relationship("VendorType", back_populates="subcategories")
    subcategory_data = relationship("VendorSubcategoryData", back_populates="subcategory")

    def __repr__(self):
        return f"<VendorSubcategory {self.id} {self.name}>"


class VendorSubcategoryData(db.Model):
    __tablename__ = "vendor_subcategory_data"
    id = Column(Integer, primary_key=True)
    vendor_id = Column(Integer, ForeignKey("vendors.id"), nullable=False)
    vendor_subcategory_id = Column(Integer, ForeignKey("vendor_subcategories.id"), nullable=False)
    attributes = Column(JSONB, nullable=True)
    media = Column(JSONB, nullable=True)

    vendor = relationship("Vendor", back_populates="subcategory_data")
    subcategory = relationship("VendorSubcategory", back_populates="subcategory_data")

    def __repr__(self):
        return f"<VendorSubcategoryData vendor={self.vendor_id} subcategory={self.vendor_subcategory_id}>"
