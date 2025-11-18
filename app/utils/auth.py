import os
from datetime import datetime, timedelta
from typing import Optional, Dict

from passlib.context import CryptContext
from jose import jwt, JWTError
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

# Read secrets from environment (set these in your .env)
JWT_SECRET = os.getenv("JWT_SECRET", "supersecretjwtkey")
JWT_ALGORITHM = os.getenv("JWT_ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

# Password hashing context (bcrypt)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme (used by dependency to read "Authorization: Bearer <token>")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")



# Password utilities

def hash_password(password: str) -> str:
    """Hash plain text password."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify plain password against stored hash."""
    return pwd_context.verify(plain_password, hashed_password)


# JWT utilities

def create_access_token(data: Dict[str, any], expires_minutes: Optional[int] = None) -> str:
    """
    Create a JWT access token.
    `data` should be a dict with claims you want to include (e.g. {"id": user.id, "email": user.email})
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=(expires_minutes or ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    token = jwt.encode(to_encode, JWT_SECRET, algorithm=JWT_ALGORITHM)
    return token


def decode_access_token(token: str) -> Dict[str, any]:
    """
    Decode and validate the JWT token.
    Raises HTTPException (401) if token is invalid/expired.
    Returns the payload dict on success.
    """
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Could not validate credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )



# FastAPI dependency

def get_current_user_payload(token: str = Depends(oauth2_scheme)) -> Dict[str, any]:
    """
    Dependency to get the decoded token payload (claims).
    Use this in protected routes. Example:
        @router.get("/me")
        def me(payload = Depends(get_current_user_payload)):
            user_id = payload.get("id")
            ...
    """
    return decode_access_token(token)
