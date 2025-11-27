from app.modules.books.repositories.BookRepository import BookRepository
from sqlalchemy.orm import Session
from app.config.db import get_db
from fastapi import Depends

def get_book_repository(db: Session = Depends(get_db)) -> BookRepository:
    return BookRepository(db)