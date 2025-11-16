from pydantic import BaseModel
import uuid
from typing import List
from datetime import datetime,date
from src.reviews.schema import ReviewModel

class Book(BaseModel):
    uid:uuid.UUID 
    title:str
    author:str 
    publisher: str 
    published_date: date 
    page_count: int 
    language:str
    created_at:datetime
    updated_at:datetime


class BookDetailModel(Book):
    reviews: List[ReviewModel]


class BookCreateModel(BaseModel):
    title:str
    author:str 
    publisher: str 
    page_count: int 
    language:str
    published_date: str


class BookUpdateModel(BaseModel):
    title:str
    author:str 
    publisher: str 
    page_count: int 
    language:str