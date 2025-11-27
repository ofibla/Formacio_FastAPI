from app.modules.books.repositories import BookRepository

class BookService:
    def __init__(self, db):
        self.db = db 
        self.repository = BookRepository(db)
    
    