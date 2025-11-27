from fastapi import APIRouter, Depends
from app.config import db
from app.modules.books.dependencies import get_book_repository
from app.modules.books.models.BookModel import Book
from app.modules.books.repositories.BookRepository import BookRepository
from app.modules.books.schemas.BookSchema import CreateBookSchema, UpdateBookSchema


router = APIRouter(prefix="/books", tags=["Books"])

@router.get("/")
def list_books(book_repo: BookRepository = Depends(get_book_repository)):
    books = book_repo.list()
    return books

@router.get("/{id}")
def get_book(id: int, book_repo: BookRepository = Depends(get_book_repository)):
    book = book_repo.get(id)
    return book

@router.post("/")
def create_book(book: CreateBookSchema, book_repo: BookRepository = Depends(get_book_repository)):
    new_book = book_repo.create(book)
    return new_book

@router.put("/{id}")
def update_book(id: int, book: UpdateBookSchema, book_repo: BookRepository = Depends(get_book_repository)): 
    updated_book = book_repo.update(id, book)
    return updated_book

@router.delete("/{id}")
def delete_book(id:int, book_repo: BookRepository = Depends(get_book_repository)):
    deleted_book = book_repo.delete(id)
    return deleted_book
