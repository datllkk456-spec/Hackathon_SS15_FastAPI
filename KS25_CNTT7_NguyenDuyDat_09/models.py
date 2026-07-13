from database import Base
from sqlalchemy import Column, Integer, String

class customerModel(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    full_name = Column(String(255))
    email = Column(String(255), unique=True, nullable=False)
    phone_number = Column(String(15), nullable=False)
    customer_type = Column(String(100), nullable=False)

