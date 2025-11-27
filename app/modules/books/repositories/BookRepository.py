from sqlalchemy.orm import Session
from app.modules.books.models.BookModel import Book
from app.modules.common.repos.BaseRepository import BaseRepository

class BookRepository(BaseRepository):
    def __init__(self, session: Session):
        super().__init__(session, Book)
