from pydantic import BaseModel, EmailStr

# User Registration Input
class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str

    class Config:
        from_attributes = True


# User Login Input
class UserLogin(BaseModel):
    email: EmailStr
    password: str

    class Config:
        from_attributes = True


# Response Schema (what API returns)
class UserResponse(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        from_attributes = True