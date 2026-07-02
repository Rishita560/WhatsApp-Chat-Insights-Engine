from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth_router
from app.routes import chat

app = FastAPI(
    title="WhatsApp Chat Insight Engine API",
    description="Backend API for WhatsApp Chat Insight Engine",
    version="1.0.0"
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # We'll restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(chat.router)

# Root Endpoint
@app.get("/")
def root():
    return {
        "message": "Welcome to WhatsApp Chat Insight Engine API"
    }

# Health Check Endpoint
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }