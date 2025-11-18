from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.auth_routes import router as auth_router


app = FastAPI(title="E-commerce API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Auth Routes
app.include_router(auth_router)

@app.get("/")
def home():
    return {"message": "E-commerce Backend Running"}
