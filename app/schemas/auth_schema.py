from pydantic import BaseModel
from typing import Optional

# Base schema for credentials
class Token(BaseModel):
    """Schema for the returned JWT token."""
    access_token: str
    token_type: str

class TokenData(BaseModel):
    """Internal schema to hold data extracted from the token."""
    user_id: Optional[int] = None

class UserRegister(BaseModel):
    """Schema for user registration request body."""
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    """Schema for user login request body."""
    email: str
    password: str