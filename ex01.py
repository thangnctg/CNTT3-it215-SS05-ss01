from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

# Danh sách database giả lập (In-memory)
products = [
    {
        "id": 1,
        "code": "SP001",
        "name": "Laptop Dell",
        "price": 15000000,
        "stock": 10
    },
    {
        "id": 2,
        "code": "SP002",
        "name": "Mouse Logitech",
        "price": 350000,
        "stock": 50
    }
]

# Schema định nghĩa dữ liệu đầu vào
class ProductCreate(BaseModel):
    code: str
    name: str
    price: float
    stock: int

# Cấu hình status_code=201 Created khi tạo thành công
@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    
    # 1. Kiểm tra xem mã sản phẩm đã tồn tại trong danh sách chưa
    for p in products:
        if p["code"] == product.code:
            # Nếu tìm thấy mã trùng, lập tức chặn lại và trả về lỗi 400
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Mã sản phẩm '{product.code}' đã tồn tại trong hệ thống."
            )
            
    # 2. Nếu không trùng, tiến hành tạo sản phẩm mới
    new_product = {
        "id": len(products) + 1,
        "code": product.code,
        "name": product.name,
        "price": product.price,
        "stock": product.stock
    }
    
    # Thêm vào database giả lập
    products.append(new_product)
    
    # 3. Trả về thông báo thành công cùng dữ liệu vừa tạo
    return {
        "message": "Create product successfully",
        "data": new_product
    }