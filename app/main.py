# app/main.py
from fastapi import FastAPI

# Import merged router
from app.routes.api_routes import router as api_router

app = FastAPI(title="E-commerce")

# Include the merged router
app.include_router(api_router)

# (Optional) Print all routes on startup for debugging
@app.on_event("startup")
def show_routes():
    print("Registered routes:")
    for route in app.routes:
        print(route.path, route.methods)




# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from app.routes.profile_routes import router as auth_router


# app = FastAPI(title="E-commerce API")

# # CORS
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Register Auth Routes
# app.include_router(auth_router)

# @app.get("/")
# def home():
    return {"message": "E-commerce Backend Running"}







# from fastapi import FastAPI
# from fastapi.middleware.cors import CORSMiddleware
# from app.routes.auth_routes import router as auth_router
# from app.routes.profile_routes import router as profile_router

# app = FastAPI(title="E-commerce API")

# # CORS
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
# )

# # Register routers
# app.include_router(auth_router)
# app.include_router(profile_router)   # <-- include profile router

# @app.get("/")
# def home():
#     return {"message": "E-commerce Backend Running"}