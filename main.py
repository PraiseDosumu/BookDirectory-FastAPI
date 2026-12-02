from fastapi import FastAPI, HTTPException, Response

app = FastAPI()

books = {
        "books": [
            {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald"},
            {"title": "To Kill a Mockingbird", "author": "Harper Lee"},
            {"title": "1984", "author": "George Orwell"}
        ]
    }


@app.get("/")
def get_root():
    return {
        "message": "Hello, Welcome to our Book Directory API!"
    }


@app.get("/health")
def get_health():
    return {
        "status": "healthy"
    }


@app.get("/books")
def get_books():
    return books


@app.get("/books/{book_title}")  # path parameter
def get_book_by_title(book_title: str):
    for book in books["books"]:
        if book["title"] == book_title:
            return book

    raise HTTPException(
        status_code=404,
        detail=f"Book with title '{book_title}' not found."
    )
