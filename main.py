from fastapi import FastAPI, Header, status
from typing import Dict, Optional, List
from pydantic import BaseModel, Field
from books import books
from datetime import datetime
from fastapi.exceptions import HTTPException


app = FastAPI()

@app.get("/")
async def hello_world():
    return {"message": "Hello World"} 

@app.get('/greet')
async def greet(name: Optional[str] = 'Balaji', 
                age: int = 0)-> dict:
    return {"greet": f"Hello {name} welcome", "age": age}

class Book(BaseModel):
    id: int
    title : str
    author : str
    publisher: str
    published_date: datetime
    page_count: int
    language: str 


class Book_Update_model(BaseModel):
    title: str
    author: str
    publisher: str
    page_count: int
    language: str


@app.get("/books", response_model= List[Book], status_code=status.HTTP_200_OK)
async def get_all_books() -> list:
    return books

@app.post("/books", status_code=status.HTTP_201_CREATED)
async def create_book(book_data: Book) -> dict:
    new_book = book_data.model_dump()
    books.append(new_book)
    return new_book
    pass

@app.get("/book/{book_id}")
async def get_book(book_id: int) -> dict:
    for book in books:
        if book_id == book["id"]:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")  


@app.put( 
            "/book/{book_id}", 
            response_model=Book, 
            status_code=status.HTTP_202_ACCEPTED, 
            description="API for updating a book based on id"
            )
async def update_book(
                    book_id: int, 
                    book_update_data:Book_Update_model
                    ) -> dict:
    for book in books:
        if book["id"] == book_id:
            update_data = book_update_data.model_dump()
            book.update(update_data)
            return book
    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND, 
                        detail="Book not found"
                        )

@app.delete(
            "/book/{book_id}", 
            status_code=status.HTTP_202_ACCEPTED, 
            description="API to delete book based on id"
            ) 
async def delete_book(book_id: int) -> dict:
    for book in books:
        if book_id == book["id"]:
            books.remove(book)
            return {
                    "message": f"Book with {id} removed",
                    "book": book
                    }
    raise HTTPException(
                        status_code=status.HTTP_404_NOT_FOUND, 
                        detail="Book not found"
                        )

# @app.post('/create_book')
# async def create_book(book_data: Book):
#     return {
#         "title": book_data.title,
#         "author": book_data.author
#     }

# @app.get('/get_headers', status_code=201)
# async def get_headers(
#     accept:str = Header(None),
#     content_type:str = Header(None)
# ):
#     request_header = {}
#     request_header["Content-Type"] = content_type
#     request_header["Accept"] = accept
#     return request_header
