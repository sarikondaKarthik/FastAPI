from fastapi import FastAPI
from app.routes.auth import router as auth_router
from app.routes.events import router as events_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(events_router)

@app.get("/")
def home():
    return {"message": "Customer Support System API is running"}