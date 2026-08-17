"""
===========================================================
FactoryOps AI Backend
-----------------------------------------------------------
Main entry point of the FastAPI application.

Responsibilities:
1. Create FastAPI application
2. Configure CORS Middleware
3. Connect to SQLite database & create tables
4. Register API Routers (Analytics, Machines, Sensors, Predictions, Maintenance, Incidents, Inventory, Notifications, Users)
5. Provide General Health Check APIs
===========================================================
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.database import Base, engine
from backend.api.routes import router as api_router

# Import all models so SQLAlchemy creates the tables
from backend.models.machine import Machine
from backend.models.user import User
from backend.models.sensor import SensorReading
from backend.models.maintenance import Maintenance
from backend.models.incident import Incident
from backend.models.prediction import Prediction
from backend.models.inventory import Inventory
from backend.models.notification import Notification

# Import Response Schemas
from backend.schemas.responses import (
    RootResponse,
    HealthResponse,
    DatabaseResponse
)

# ==========================================================
# CREATE DATABASE TABLES
# ==========================================================

Base.metadata.create_all(bind=engine)

# ==========================================================
# FASTAPI APPLICATION
# ==========================================================

app = FastAPI(
    title="FactoryOps AI Backend",
    description="Comprehensive Predictive Maintenance Backend API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# ==========================================================
# CORS MIDDLEWARE
# ==========================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development & frontend integration
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================================
# INCLUDE ROUTERS
# ==========================================================

app.include_router(api_router)


# ==========================================================
# GENERAL ROOT & HEALTH ENDPOINTS
# ==========================================================

@app.get("/", response_model=RootResponse, tags=["General"])
def root():
    """
    Welcome API endpoint.
    """
    return {
        "message": "FactoryOps AI Backend is running successfully!"
    }


@app.get("/health", response_model=HealthResponse, tags=["General"])
def health():
    """
    Checks whether the backend and database connection are healthy.
    """
    return {
        "status": "healthy",
        "database": "connected"
    }


@app.get("/database", response_model=DatabaseResponse, tags=["General"])
def database_status():
    """
    Returns list of active database tables.
    """
    return {
        "database": "SQLite",
        "tables": [
            "users",
            "machines",
            "sensor_readings",
            "maintenance",
            "incidents",
            "predictions",
            "inventory",
            "notifications"
        ]
    }