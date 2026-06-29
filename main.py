"""
PHẦN 1: THIẾT KẾ ROUTING HỆ THỐNG

Chủ đề chọn: Quản lý sản phẩm (Products)

Danh sách endpoint dự kiến:

Method | Endpoint              | Mục đích
-------|----------------------|--------------------------------
GET    | /products            | Lấy danh sách sản phẩm
GET    | /products/detail     | Xem chi tiết sản phẩm
POST   | /products            | Thêm sản phẩm mới
PUT    | /products/update     | Cập nhật sản phẩm
DELETE | /products/delete     | Xóa sản phẩm
GET    | /products/statistics | Xem thống kê sản phẩm
GET    | /products/available  | Danh sách sản phẩm còn hàng
GET    | /products/expensive  | Danh sách sản phẩm giá cao


PHẦN 2: PHÂN TÍCH INPUT / OUTPUT

Input:
- Danh sách products (list dict)
- Mỗi product gồm:
  + id
  + name
  + price
  + quantity (có thể thiếu hoặc sai dữ liệu)

Output:
- Danh sách sản phẩm theo từng endpoint
- Hoặc message nếu không có dữ liệu phù hợp


PHẦN 3: ĐỀ XUẤT GIẢI PHÁP

Giải pháp 1: Dùng for loop
- Duyệt danh sách products
- Kiểm tra điều kiện thủ công
- Append kết quả

Giải pháp 2: List comprehension
- Lọc nhanh trong 1 dòng
- Khó kiểm soát lỗi dữ liệu hơn


PHẦN 4: SO SÁNH

Tiêu chí              | for loop        | list comprehension
---------------------|-----------------|-------------------
Dễ kiểm soát lỗi     | Cao             | Trung bình
Dễ đọc               | Cao             | Trung bình
Ngắn gọn             | Thấp            | Cao

Lựa chọn: for loop

Lý do:
- Dễ xử lý dữ liệu thiếu/invalid
- Phù hợp bài nhập môn FastAPI
- Dễ mở rộng logic từng endpoint


PHẦN 5: CODE FASTAPI
"""

from fastapi import FastAPI

app = FastAPI()

products = [
    {"id": 1, "name": "Laptop", "price": 1500, "quantity": 5},
    {"id": 2, "name": "Mouse", "price": 20, "quantity": 50},
    {"id": 3, "name": "Keyboard", "price": 45, "quantity": 0},
    {"id": 4, "name": "Monitor", "price": 300, "quantity": 8},
    {"id": 5, "name": "USB Cable", "price": 5}
]

@app.get("/products")
def get_products():
    return {"message": "Danh sách sản phẩm", "data": products}


@app.get("/products/detail")
def get_product_detail():
    return {"message": "Chi tiết sản phẩm (demo)", "data": products[0]}


@app.post("/products")
def add_product():
    return {"message": "Thêm sản phẩm mới thành công"}


@app.put("/products/update")
def update_product():
    return {"message": "Cập nhật sản phẩm thành công"}


@app.delete("/products/delete")
def delete_product():
    return {"message": "Xóa sản phẩm thành công"}


@app.get("/products/statistics")
def product_statistics():
    total = len(products)
    available = 0

    for p in products:
        if "quantity" in p and p["quantity"] > 0:
            available += 1

    return {
        "message": "Thống kê sản phẩm",
        "total_products": total,
        "available_products": available
    }


@app.get("/products/available")
def get_available_products():
    result = []

    for p in products:
        if "quantity" in p and p["quantity"] > 0:
            result.append(p)

    return {
        "message": "Danh sách sản phẩm còn hàng",
        "data": result
    }


@app.get("/products/expensive")
def get_expensive_products():
    result = []

    for p in products:
        if "price" in p and p["price"] >= 100:
            result.append(p)

    return {
        "message": "Danh sách sản phẩm giá cao",
        "data": result
    }