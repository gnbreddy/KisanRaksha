from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    phone_number = Column(String, unique=True, index=True)
    full_name = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Scan(Base):
    __tablename__ = "scans"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    image_url = Column(Text)
    disease_detected = Column(String)
    confidence_score = Column(Float)
    cure_suggested = Column(Text)
    scan_date = Column(DateTime(timezone=True), server_default=func.now())

class MarketPrice(Base):
    __tablename__ = "market_prices"

    id = Column(Integer, primary_key=True, index=True)
    state = Column(String)
    district = Column(String)
    market = Column(String)
    commodity = Column(String)
    price = Column(Float)
    last_updated = Column(DateTime(timezone=True), server_default=func.now())