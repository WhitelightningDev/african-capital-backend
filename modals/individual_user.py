from sqlalchemy import Column, Integer, String, DateTime, func
from database import Base

class IndividualUser(Base):
    __tablename__ = "individual_users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    surname = Column(String(100), nullable=False)
    id_number = Column(String(50), unique=True, nullable=False)
    address = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    bank_details = Column(String(255))
    password = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())