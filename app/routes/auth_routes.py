from fastapi import APIRouter
from app.schemas.auth_schema import UserRegister, UserLogin
from app.controllers.auth_controller import register_user, login_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
def register(data: UserRegister):
    return register_user(data)

@router.post("/login")
def login(data: UserLogin):
    return login_user(data)
