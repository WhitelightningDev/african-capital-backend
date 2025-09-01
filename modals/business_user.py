from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base

class BusinessUser(Base):
    __tablename__ = "business_users"

    id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String(255), nullable=False)
    company_reg = Column(String(100), unique=True, nullable=False)
    registered_address = Column(String(255), nullable=False)
    director_name = Column(String(150), nullable=False)
    director_contact = Column(String(50), nullable=False)
    business_bank_details = Column(String(255))
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())