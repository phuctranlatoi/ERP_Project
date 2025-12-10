"""
AI Warehouse Optimization Service
Main FastAPI Application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes import forecast, slotting, expiry, routing
from config import API_PREFIX

app = FastAPI(
    title="AI Warehouse Optimization",
    description="AI Service for ERP Warehouse Management",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(forecast.router, prefix=API_PREFIX, tags=["Forecasting"])
app.include_router(slotting.router, prefix=API_PREFIX, tags=["Slotting"])
app.include_router(expiry.router, prefix=API_PREFIX, tags=["Expiry"])
app.include_router(routing.router, prefix=API_PREFIX, tags=["Routing"])


@app.get("/")
def root():
    return {"message": "AI Warehouse Optimization Service", "status": "running"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
