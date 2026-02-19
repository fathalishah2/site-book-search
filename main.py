from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional

app = FastAPI()

# اضافه کردن CORS برای اجازه دادن به مرورگر جهت دریافت اطلاعات
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # در پروژه‌های واقعی اینجا آدرس سایت رو میدن، اما برای تست ستاره میذاریم
    allow_methods=["*"],
    allow_headers=["*"],
)

# database
books_db = [
    {"id": 1, "title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "publisher": "Scribner"},
    {"id": 2, "title": "1984", "author": "George Orwell", "publisher": "Secker & Warburg"},
    {"id": 3, "title": "The Hobbit", "author": "J.R.R. Tolkien", "publisher": "Allen & Unwin"},
    {"id": 4, "title": "Principles", "author": "Ray Dalio", "publisher": "Simon & Schuster"},
]

@app.get("/")
def read_root():
    return {"message": "Hello World!"}

@app.get("/hello/{name}")
def say_hello(name: str) -> dict:
    return {"message": f"Hello {name}!"}

@app.get("/search-books/")
def search_books(q: Optional[str] = None):
    # اگر چیزی سرچ نشد، کل کتاب‌ها رو برگردون
    if not q:
        return books_db
    
    # جستجو در دیتابیس
    results = []
    query = q.lower()
    for book in books_db:
        if (query in book["title"].lower() or 
            query in book["author"].lower() or 
            query in book["publisher"].lower()):
            results.append(book)
            
    return results