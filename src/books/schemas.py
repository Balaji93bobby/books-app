from pydantic import BaseModel
from datetime import datetime

class Book(BaseModel):
    id: int
    title: str
    author: str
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
