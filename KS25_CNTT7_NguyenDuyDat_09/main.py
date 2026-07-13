from fastapi import FastAPI, Depends, HTTPException, status
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from models import customerModel
from schemas import CustomerDTO
from customer_services import get_All_Customer, get_Customer_By_ID, add_new_customer, delete_customer
import customer_services

app = FastAPI(
    title="Customer Management"
)

Base.metadata.create_all(bind=engine)

# Kiểm tra trạng thái hoạt động của server
@app.get("/")
def get_root():
    return {
        "messgae": "API đang chạy",
        "data": None
    }

# Lấy danh sách toàn bộ khách hàng
@app.get("/customers", tags=["Customers"], status_code=status.HTTP_200_OK)
def get_All_Customer(db: Session = Depends(get_db)):
    customer_data = customer_services.get_All_Customer(db)
    return{
        "status_code": 200,
        "message": "Lấy thành công danh sách khách hàng"
    }

# Lấy danh sách khách hàng theo ID
@app.get("/customers/{customer_id}", tags=["Customers"], status_code=status.HTTP_200_OK)
def get_Customer_By_ID(customer_id: int, db: Session = Depends(get_db)):
    customer_data = customer_services.get_Customer_By_ID(db, customer_id)
    return{
        "status_code": 200,
        "message": "Lấy thành công danh sách khách hàng"
    }

# Xóa khách hàng
@app.delete("/customers/{customer_id}", tags=["Customers"], status_code=status.HTTP_200_OK)
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    customer_data = customer_services.delete_customer(customer_id, db)
    return{
        "Status_code": 200,
        "data": None
    }

# Thêm mới khách hàng
@app.post("/customer", tags=["Customers"], status_code=status.HTTP_201_CREATED)
def create_new_customer(db: Session = Depends(get_db), customer = CustomerDTO):
    customer_data = add_new_customer(db, customer)
    return{
        "Status_code": 201,
        "message": "Đã thêm thành công khách hàng",
        "data": customer_data
    }

