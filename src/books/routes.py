from fastapi import status, HTTPException, APIRouter
from typing import Optional, List
from src.books.schemas import Book_Update_model, Book
from src.books.book_data import books

book_router =APIRouter()

@book_router.get("/", response_model= List[Book], status_code=status.HTTP_200_OK)
async def get_all_books() -> list:
    return books

@book_router.post("/", status_code=status.HTTP_201_CREATED)
async def create_book(book_data: Book) -> dict:
    new_book = book_data.model_dump()
    books.append(new_book)
    return new_book
    pass

@book_router.get("/{book_id}")
async def get_book(book_id: int) -> dict:
    for book in books:
        if book_id == book["id"]:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")  


@book_router.put( 
            "/{book_id}", 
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

@book_router.delete(
            "/{book_id}", 
            status_code=status.HTTP_202_ACCEPTED, 
            description="API to delete book based on id"
            ) 
async def delete_book(book_id: int) -> dict:
    for book in books:
        if book_id == book["id"]:
            books.remove(book)
            return {"message": f"Book with id: {book_id} removed", "book": book}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
