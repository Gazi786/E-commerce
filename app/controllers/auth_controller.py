from fastapi import HTTPException, status
from app.models.user_model import find_user_by_email, create_user
from app.utils.auth import (
    hash_password,
    verify_password,
    create_access_token
)

def register_user(data):
    # Check existing email
    existing = find_user_by_email(data.email)
    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Hash password
    hashed_pass = hash_password(data.password)

    # Create user in DB (use role if provided)
    create_user(
        name=data.name,
        email=data.email,
        password=hashed_pass,
        role=getattr(data, "role", "user")
    )

    return {"message": "User registered successfully!"}


def login_user(data):
    # Find user by email
    user = find_user_by_email(data.email)

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Verify password
    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Incorrect password")

    # Add role to token payload
    token_payload = {
        "id": user["id"],
        "email": user["email"],
        "role": user.get("role", "user")
    }

    token = create_access_token(token_payload)

    # Return response
    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer",
        "user": {
            "id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "role": user.get("role", "user")
        }
    }

