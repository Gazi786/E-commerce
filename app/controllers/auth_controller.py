from fastapi import HTTPException, status
from app.models.user_model import find_user_by_email, create_user
from app.utils.auth import hash_password, verify_password, create_access_token

def register_user(data):
    existing = find_user_by_email(data.email)
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_pass = hash_password(data.password)

    create_user(
        name=data.name,
        email=data.email,
        password=hashed_pass
    )

    return {"message": "User registered successfully!"}


def login_user(data):
    user = find_user_by_email(data.email)
    
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Incorrect password")

    token = create_access_token({"id": user["id"], "email": user["email"]})

    return {
        "message": "Login successful",
        "access_token": token,
        "token_type": "bearer"
    }
