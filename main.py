from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

books = [
      {
        "id": 1,
        "title": "The Guide",
        "author": "R K Narayan",
        "genre": "Fiction",
        "language": "English"
        },
        {
        "id": 2,
        "title": "Wings of Fire",
        "author": "A P J Abdul Kalam",
        "genre": "Biography",
        "language": "English"
         }
]

@app.get("/books")
def get_books():
    return books

class BookCreate(BaseModel):
 title: str
 author: str
 genre: str
 language: str
 
@app.post("/books",status_code=201)
def create_book(book: BookCreate):
    new_id = max([book["id"] for book in books], default=0) + 1
    new_book = {
            "id": new_id,
            "title": book.title,
            "author": book.author,
            "genre": book.genre,
            "language": book.language
            }
    books.append(new_book)
    return {
        "detail": "Book created successfully",
        "book": new_book
    }