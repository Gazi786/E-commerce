# app/routes/api_routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from typing import Dict

# Auth imports
from app.schemas.auth_schema import UserRegister, UserLogin
from app.controllers.auth_controller import register_user, login_user

# Profile imports
from app.utils.auth import get_current_user
from app.schemas.profile_schema import ProfileOut, ProfileUpdate
from app.controllers.profile_controller import view_profile, edit_profile

router = APIRouter()  # No global prefix; endpoints include their own prefixes below

# -----------------------
# Authentication routes
# -----------------------
auth_router = APIRouter(prefix="/auth", tags=["Authentication"])

@auth_router.post("/register", status_code=201)
def register(data: UserRegister):
    """
    Register a new user. Returns whatever register_user controller returns.
    """
    return register_user(data)

@auth_router.post("/login")
def login(data: UserLogin):
    """
    Login user and return an access token. Controller should return
    {"access_token": ..., "token_type": "bearer"}.
    """
    return login_user(data)

router.include_router(auth_router)


# -----------------------
# Profile routes
# -----------------------
profile_router = APIRouter(prefix="/profile", tags=["Profile"])

def _require_user_dict(user: Dict):
    """
    Ensure current_user dependency returned a dict and contains 'id'.
    Raises 401 if invalid.
    """
    if not user or not isinstance(user, dict) or "id" not in user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid authentication payload")
    return user

@profile_router.get("/", response_model=ProfileOut)
def get_profile(current_user: Dict = Depends(get_current_user)):
    user = _require_user_dict(current_user)
    # controller expects current_user dict: e.g., {"id":..., "email":...}
    return view_profile(user)

@profile_router.put("/", response_model=ProfileOut)
def update_profile(payload: ProfileUpdate, current_user: Dict = Depends(get_current_user)):
    user = _require_user_dict(current_user)
    return edit_profile(user, payload)

router.include_router(profile_router)
