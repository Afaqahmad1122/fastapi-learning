from fastapi import FastAPI

app = FastAPI()


BOOKS = [
    {"title": "Atomic Habits", "author": "James Clear", "year": 2018},
    {"title": "The Alchemist", "author": "Paulo Coelho", "year": 1988},
    {"title": "Rich Dad Poor Dad", "author": "Robert Kiyosaki", "year": 1997},
    {"title": "Deep Work", "author": "Cal Newport", "year": 2016},
    {"title": "Clean Code", "author": "Robert C. Martin", "year": 2008}
]

@app.get("/")
def first_api():
    return BOOKS

@app.get("/books/{book_title}")
def get_book(book_title: str):
    for book in BOOKS:
        if(book["title"].casefold() == book_title.casefold()):
            return book
    return {"message": "Book not found"}