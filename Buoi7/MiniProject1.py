from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class Book(BaseModel):
    id: int
    ten_sach: str
    tac_gia: str
    nam_xuat_ban: int
    so_luong: int

danh_sach_sach = [
    {
        "id": 1,
        "ten_sach": "Nhà Giả Kim",
        "tac_gia": "Paulo Coelho",
        "nam_xuat_ban": 1988,
        "so_luong": 5
    },
    {
        "id": 2,
        "ten_sach": "Dế Mèn Phiêu Lưu Ký",
        "tac_gia": "Tô Hoài",
        "nam_xuat_ban": 1941,
        "so_luong": 10
    },
    {
        "id": 3,
        "ten_sach": "Tuổi Trẻ Đáng Giá Bao Nhiêu",
        "tac_gia": "Rosie Nguyễn",
        "nam_xuat_ban": 2016,
        "so_luong": 7
    }
]

@app.get("/api/v1/books", response_model=List[Book])
def get_all_books():
    return danh_sach_sach

@app.post("/api/v1/books", response_model=Book)
def create_book(book: Book):
    for b in danh_sach_sach:
        if b["id"] == book.id:
            raise HTTPException(status_code=400, detail=f"Sách với id {book.id} đã tồn tại")
    
    danh_sach_sach.append(book.model_dump())
    return book

@app.get("/api/v1/books/{book_id}", response_model=Book)
def get_book(book_id: int):
    for b in danh_sach_sach:
        if b["id"] == book_id:
            return b
    raise HTTPException(status_code=404, detail=f"Không tìm thấy sách với id: {book_id}")

@app.put("/api/v1/books/{book_id}", response_model=Book)
def update_book(book_id: int, updated_book: Book):
    for index, b in enumerate(danh_sach_sach):
        if b["id"] == book_id:
            danh_sach_sach[index] = updated_book.model_dump()
            danh_sach_sach[index]["id"] = book_id 
            return danh_sach_sach[index]
            
    raise HTTPException(status_code=404, detail=f"Không tìm thấy sách với id: {book_id}")

@app.delete("/api/v1/books/{book_id}", response_model=Book)
def delete_book(book_id: int):
    for index, b in enumerate(danh_sach_sach):
        if b["id"] == book_id:
            deleted_book = danh_sach_sach.pop(index)
            return deleted_book

    raise HTTPException(status_code=404, detail=f"Không tìm thấy sách với id: {book_id}")