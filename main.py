from fastapi import FastAPI, Header
from typing import Optional
from pydantic import BaseModel


app = FastAPI()

@app.get("/")
async def hello_world():
    return {"message": "Hello World"} 

@app.get('/greet')
async def greet(name: Optional[str] = 'Balaji', 
                age: int = 0)-> dict:
    return {"greet": f"Hello {name} welcome", "age": age}

class bookCreateModel(BaseModel):
    title : str
    author : str

@app.post('/create_book')
async def create_book(book_data: bookCreateModel):
    return {
        "title": book_data.title,
        "author": book_data.author
    }
    
@app.get('/get_headers', status_code=201)
async def get_headers(
    accept:str = Header(None),
    content_type:str = Header(None)
):
    request_header = {}
    request_header["Content-Type"] = content_type 
    request_header["Accept"] = accept
    return request_header