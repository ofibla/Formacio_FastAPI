from sqlalchemy import Column, Integer, String, Float
from app.config.db import Base

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(120), nullable=False)
    author = Column(String(80), nullable=False)
    published_date = Column(String(10), nullable=False)
    price = Column(Float, nullable=False)
