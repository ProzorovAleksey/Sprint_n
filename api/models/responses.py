from datetime import datetime
from typing import Optional
from pydantic import BaseModel, EmailStr


class LoginResponse(BaseModel):
    class LoginUser(BaseModel):
        id: int
        name: str
        email: EmailStr
        avatar: Optional[str] = None
        admin: bool
    class LoginToken(BaseModel):
        access_token: str

    user: LoginUser
    token: LoginToken

class RegUserResponse(BaseModel):
    class RegUser(BaseModel):
        id: int
        name: str
        email: EmailStr

    class TokenRegResponse(BaseModel):
        access_token: str

    user: RegUser
    access_token: TokenRegResponse

class RegInvalidUserResponse(BaseModel):
    statusCode: int
    message: str

class CreateAndUpdateAdResponse(BaseModel):
    category: str
    city: str
    condition: str
    createdAt: datetime
    description: str
    id: int
    img1: Optional[str] = None
    img2: Optional[str] = None
    img3: Optional[str] = None
    isFavorite: Optional[bool] = None
    name: str
    owner: int
    price: float
    updatedAt: datetime

class DeleteAdResponse(BaseModel):
    message: str

class UpdateAnAuthAdResponse(BaseModel):
    message: str