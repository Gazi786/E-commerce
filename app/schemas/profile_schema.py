from pydantic import BaseModel, EmailStr
from typing import Optional

class ProfileOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: Optional[str] = None
    bio: Optional[str] = None

    class Config:
        orm_mode = True


class ProfileUpdate(BaseModel):
    name: Optional[str]
    phone: Optional[str]
    bio: Optional[str]





# from pydantic import BaseModel, EmailStr
# from typing import Optional

# class ProfileOut(BaseModel):
#     id: int
#     name: str
#     email: EmailStr
#     phone: Optional[str] = None
#     bio: Optional[str] = None

#     class Config:
#         orm_mode = True

# class ProfileUpdate(BaseModel):
#     name: Optional[str]
#     phone: Optional[str]
#     bio: Optional[str]

