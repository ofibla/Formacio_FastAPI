from pydantic import BaseModel, Field, field_validator
from datetime import date, datetime
from typing import Optional

class BookBase(BaseModel):
    title: str = Field(..., min_length=3, max_length=120)
    author: str = Field(..., min_length=3, max_length=80)
    published_date: str = Field(..., pattern='\d{4}-\d{2}-\d{2}$')
    price: float = Field(..., gt=0, le=999999.99)

    @field_validator('published_date', mode='before')
    def validate_published_date(cls, value):
        if isinstance(value, str):
            try:
                date_obj = datetime.strptime(value, '%Y-%m-%d').date()
                
                if date_obj > date.today():
                    raise ValueError('Published date cannot be in the future')
                
                return value
        
            except ValueError:
                raise ValueError('Invalid date format. Use YYYY-MM-DD')

class CreateBookSchema(BookBase):
    pass

class UpdateBookSchema(BookBase):
    pass
