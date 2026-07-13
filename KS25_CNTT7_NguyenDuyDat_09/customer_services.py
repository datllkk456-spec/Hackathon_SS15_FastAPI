from sqlalchemy.orm import Session
from database import Base
from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError
from models import customerModel
from schemas import CustomerDTO

# Lấy danh sách toàn bộ khách hàng
def get_All_Customer(db: Session):
    return db.query(customerModel).all()

# Lấy danh sách khách hàng theo ID
def get_Customer_By_ID(db: Session, Customer_id: int):
    result = db.query(customerModel).filter(customerModel.id == Customer_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="Không tìm thấy khách hàng")
    return result

def delete_customer(customer_id: int, db: Session):
    delete_data = get_Customer_By_ID(db, customer_id)
    db.delete(delete_data)
    db.commit()
    if not delete_data: 
        raise HTTPException(status_code=404, detail="không tìm thấy khách hàng")
    return delete_data

# Thêm Khách hàng mới
def add_new_customer(customer: CustomerDTO, db: Session):
    try:
        new_customer = customerModel(
            name = customer.full_name,
            mail = customer.email,
            number = customer.phone_number,
            type = customer.customer_type
        )
        db.add(new_customer)
        db.commit()
        db.refresh(new_customer)
        return new_customer
    except SQLAlchemyError:
        raise HTTPException(status_code="500", detail="Lỗi database không xác định")
    
