from sqlmodel import SQLModel


class Book(SQLModel):
    id: int
    title: str
    author: str
    publisher: str
    published_date: str
    page_count: int
    language: str