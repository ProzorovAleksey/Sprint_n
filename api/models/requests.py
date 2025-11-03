from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class RegUserRequest(BaseModel):
    email: EmailStr
    password: str
    submitPassword: str

class CreateAdRequest(BaseModel):
    name: str
    category: str
    condition: str
    city: str
    description: str
    price: int
    image: Optional[str] = Field(None, description="URL изображения")

class UpdateAdRequest(BaseModel):
    name: str
    category: str
    condition: str
    city: str
    description: str
    price: int
    img1: Optional[str] = Field(None, description="URL изображения")
    img2: Optional[str] = Field(None, description="URL изображения")
    img3: Optional[str] = Field(None, description="URL изображения")
