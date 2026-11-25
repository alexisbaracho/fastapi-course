from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Annotated, Optional

class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True
    # Schema para definir como o usuário deve enviar o request para a API
    # Deve obrigatoriamente conte title, content e opcionalmente published. E precisam estar nos valores indicados
    # Caso o usuário não forneça nesse exato molde, a API não processa o request

class PostCreate (PostBase):
    pass
# Essencialmente, PostCreate faz o mesmo que PostBase

class User(BaseModel):
    id: int
    email: EmailStr


class PostResponse(PostBase):
    id: int
    created_at: datetime
    owner_id: int
    owner: User
    
    class Config:
        orm_mode = True


class PostOut(BaseModel):
    Post: PostResponse
    votes: int

    class Config:
            orm_mode = True


class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    class Config:
        orm_mode = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    id: Optional[int]


class Vote(BaseModel):
    post_id: int
    vote_dir: int = Field(..., ge=-1, le=1)
    