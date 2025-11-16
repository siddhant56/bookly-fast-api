from pydantic import BaseModel,Field
import uuid 
from datetime import datetime
from typing import List
from src.books.schema import Book

class UserCreate(BaseModel):
    username:str  = Field(max_length = 8)
    email:str  = Field(max_length = 40)
    password: str = Field(min_length = 6)
    first_name:str
    last_name:str


class UserModel(BaseModel):
    uid : uuid.UUID
    username: str
    email:str
    first_name:str
    password_hash:str = Field(exclude=True)
    last_name:str
    is_verified: bool = Field(default=False)
    created_at:datetime 
    updated_at:datetime 
    



class UserBookModel(UserModel):
    books: List[Book]

class UserLoginModel(BaseModel):
    email:str  = Field(max_length = 40)
    password: str = Field(min_length = 6)