"""
===========================================================
Pydantic Schemas for FactoryOps API
-----------------------------------------------------------
Defines data structures, request validation, response models,
and rich Swagger UI example values for all endpoints.
===========================================================
"""

from pydantic import BaseModel, ConfigDict, Field
from typing import Optional, List
from datetime import date, datetime


# ==========================================================
# GENERAL & HEALTH SCHEMAS
# ==========================================================

class RootResponse(BaseModel):
    message: str = Field(..., examples=["FactoryOps AI Backend is running successfully!"])


class HealthResponse(BaseModel):
    status: str = Field(..., examples=["healthy"])
    database: str = Field(..., examples=["connected"])


class DatabaseResponse(BaseModel):
    database: str = Field(..., examples=["SQLite"])
    tables: List[str] = Field(..., examples=[["users", "machines", "sensor_readings", "maintenance", "incidents", "predictions", "inventory", "notifications"]])


# ==========================================================
# MACHINE SCHEMAS
# ==========================================================

class MachineBase(BaseModel):
    machine_code: str = Field(..., description="Unique code of the machine", examples=["M001"])
    machine_name: str = Field(..., description="Human readable name", examples=["CNC Machine 1"])
    machine_type: Optional[str] = Field("CNC Machine", examples=["CNC Machine"])
    location: Optional[str] = Field("Production Line A", examples=["Production Line A"])
    manufacturer: Optional[str] = Field("Siemens", examples=["Siemens"])
    installation_date: Optional[date] = Field(None, examples=["2024-01-15"])
    last_service_date: Optional[date] = Field(None, examples=["2026-07-20"])
    status: Optional[str] = Field("Running", examples=["Running"])
    operating_hours: Optional[int] = Field(1200, examples=[1200])


class MachineCreate(MachineBase):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "machine_code": "M001",
                "machine_name": "CNC Machine 1",
                "machine_type": "CNC Machine",
                "location": "Production Line A",
                "manufacturer": "Siemens",
                "installation_date": "2024-01-15",
                "last_service_date": "2026-07-20",
                "status": "Running",
                "operating_hours": 1200
            }
        }
    )


class MachineUpdate(BaseModel):
    machine_name: Optional[str] = Field(None, examples=["CNC Machine 1 Refurbished"])
    machine_type: Optional[str] = Field(None, examples=["CNC Machine"])
    location: Optional[str] = Field(None, examples=["Production Line B"])
    manufacturer: Optional[str] = Field(None, examples=["Siemens"])
    last_service_date: Optional[date] = Field(None, examples=["2026-08-10"])
    status: Optional[str] = Field(None, examples=["Maintenance"])
    operating_hours: Optional[int] = Field(None, examples=[1400])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "machine_name": "CNC Machine 1 Refurbished",
                "status": "Maintenance",
                "last_service_date": "2026-08-10"
            }
        }
    )


class MachineResponse(MachineBase):
    id: int = Field(..., examples=[1])
    created_at: Optional[datetime] = Field(None, examples=["2026-08-11T09:00:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "machine_code": "M001",
                "machine_name": "CNC Machine 1",
                "machine_type": "CNC Machine",
                "location": "Production Line A",
                "manufacturer": "Siemens",
                "installation_date": "2024-01-15",
                "last_service_date": "2026-07-20",
                "status": "Running",
                "operating_hours": 1200,
                "created_at": "2026-08-11T09:00:00Z"
            }
        }
    )


# ==========================================================
# SENSOR READING SCHEMAS
# ==========================================================

class SensorReadingBase(BaseModel):
    temperature: Optional[float] = Field(55.4, examples=[55.4])
    vibration: Optional[float] = Field(1.8, examples=[1.8])
    pressure: Optional[float] = Field(100.2, examples=[100.2])
    current: Optional[float] = Field(9.5, examples=[9.5])
    rpm: Optional[float] = Field(2400.0, examples=[2400.0])
    humidity: Optional[float] = Field(42.0, examples=[42.0])
    voltage: Optional[float] = Field(415.0, examples=[415.0])


class SensorReadingCreate(SensorReadingBase):
    machine_id: int = Field(..., examples=[1])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "machine_id": 1,
                "temperature": 55.4,
                "vibration": 1.8,
                "pressure": 100.2,
                "current": 9.5,
                "rpm": 2400.0,
                "humidity": 42.0,
                "voltage": 415.0
            }
        }
    )


class SensorReadingResponse(SensorReadingBase):
    id: int = Field(..., examples=[101])
    machine_id: int = Field(..., examples=[1])
    anomaly_flag: Optional[bool] = Field(False, examples=[False])
    timestamp: Optional[datetime] = Field(None, examples=["2026-08-11T09:30:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 101,
                "machine_id": 1,
                "temperature": 55.4,
                "vibration": 1.8,
                "pressure": 100.2,
                "current": 9.5,
                "rpm": 2400.0,
                "humidity": 42.0,
                "voltage": 415.0,
                "anomaly_flag": False,
                "timestamp": "2026-08-11T09:30:00Z"
            }
        }
    )


# ==========================================================
# PREDICTION SCHEMAS
# ==========================================================

class PredictionResponse(BaseModel):
    id: int = Field(..., examples=[1])
    machine_id: int = Field(..., examples=[1])
    health_score: Optional[float] = Field(94.5, examples=[94.5])
    failure_probability: Optional[float] = Field(5.5, examples=[5.5])
    risk_level: Optional[str] = Field("Low", examples=["Low"])
    predicted_failure: Optional[str] = Field("Normal Operation", examples=["Normal Operation"])
    recommendation: Optional[str] = Field("All parameters normal. Continue routine monitoring.", examples=["All parameters normal. Continue routine monitoring."])
    prediction_time: Optional[datetime] = Field(None, examples=["2026-08-11T09:30:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "machine_id": 1,
                "health_score": 94.5,
                "failure_probability": 5.5,
                "risk_level": "Low",
                "predicted_failure": "Normal Operation",
                "recommendation": "All parameters normal. Continue routine monitoring.",
                "prediction_time": "2026-08-11T09:30:00Z"
            }
        }
    )


# ==========================================================
# MAINTENANCE SCHEMAS
# ==========================================================

class MaintenanceBase(BaseModel):
    maintenance_type: Optional[str] = Field("Preventive", examples=["Oil Change & Inspection"])
    description: Optional[str] = Field(None, examples=["Routine hydraulic oil top up and filter cleaning."])
    maintenance_date: Optional[date] = Field(None, examples=["2026-08-01"])
    performed_by: Optional[str] = Field(None, examples=["Rahul Sharma"])
    cost: Optional[float] = Field(4500.0, examples=[4500.0])
    next_due_date: Optional[date] = Field(None, examples=["2026-11-01"])
    status: Optional[str] = Field("Completed", examples=["Completed"])


class MaintenanceCreate(MaintenanceBase):
    machine_id: int = Field(..., examples=[1])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "machine_id": 1,
                "maintenance_type": "Oil Change & Inspection",
                "description": "Routine hydraulic oil top up and filter cleaning.",
                "maintenance_date": "2026-08-01",
                "performed_by": "Rahul Sharma",
                "cost": 4500.0,
                "next_due_date": "2026-11-01",
                "status": "Completed"
            }
        }
    )


class MaintenanceUpdate(BaseModel):
    maintenance_type: Optional[str] = Field(None, examples=["Oil Change & Inspection"])
    description: Optional[str] = Field(None, examples=["Completed replacement of hydraulic oil filters."])
    maintenance_date: Optional[date] = Field(None, examples=["2026-08-01"])
    performed_by: Optional[str] = Field(None, examples=["Rahul Sharma"])
    cost: Optional[float] = Field(None, examples=[4800.0])
    next_due_date: Optional[date] = Field(None, examples=["2026-11-01"])
    status: Optional[str] = Field(None, examples=["Completed"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": "Completed",
                "cost": 4800.0,
                "description": "Completed replacement of hydraulic oil filters."
            }
        }
    )


class MaintenanceResponse(MaintenanceBase):
    id: int = Field(..., examples=[10])
    machine_id: int = Field(..., examples=[1])
    created_at: Optional[datetime] = Field(None, examples=["2026-08-01T10:00:00Z"])
    updated_at: Optional[datetime] = Field(None, examples=["2026-08-01T14:30:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 10,
                "machine_id": 1,
                "maintenance_type": "Oil Change & Inspection",
                "description": "Routine hydraulic oil top up and filter cleaning.",
                "maintenance_date": "2026-08-01",
                "performed_by": "Rahul Sharma",
                "cost": 4500.0,
                "next_due_date": "2026-11-01",
                "status": "Completed",
                "created_at": "2026-08-01T10:00:00Z",
                "updated_at": "2026-08-01T14:30:00Z"
            }
        }
    )


# ==========================================================
# INCIDENT SCHEMAS
# ==========================================================

class IncidentBase(BaseModel):
    incident_type: str = Field(..., examples=["High Temperature Spike"])
    description: Optional[str] = Field(None, examples=["Spike in motor operating temperature above baseline limit."])
    severity: Optional[str] = Field("Medium", examples=["Medium"])
    incident_date: Optional[date] = Field(None, examples=["2026-08-05"])
    status: Optional[str] = Field("Resolved", examples=["Resolved"])
    root_cause: Optional[str] = Field(None, examples=["Cooling fan clogged with dust"])
    action_taken: Optional[str] = Field(None, examples=["Cleaned radiator coils and tested airflow."])


class IncidentCreate(IncidentBase):
    machine_id: int = Field(..., examples=[1])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "machine_id": 1,
                "incident_type": "High Temperature Spike",
                "description": "Spike in motor operating temperature above baseline limit.",
                "severity": "Medium",
                "incident_date": "2026-08-05",
                "status": "Resolved",
                "root_cause": "Cooling fan clogged with dust",
                "action_taken": "Cleaned radiator coils and tested airflow."
            }
        }
    )


class IncidentUpdate(BaseModel):
    incident_type: Optional[str] = Field(None, examples=["High Temperature Spike"])
    description: Optional[str] = Field(None, examples=["Updated root cause description."])
    severity: Optional[str] = Field(None, examples=["High"])
    status: Optional[str] = Field(None, examples=["Resolved"])
    root_cause: Optional[str] = Field(None, examples=["Cooling fan failure"])
    action_taken: Optional[str] = Field(None, examples=["Replaced cooling fan motor."])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "status": "Resolved",
                "root_cause": "Cooling fan failure",
                "action_taken": "Replaced cooling fan motor."
            }
        }
    )


class IncidentResponse(IncidentBase):
    id: int = Field(..., examples=[5])
    machine_id: int = Field(..., examples=[1])
    created_at: Optional[datetime] = Field(None, examples=["2026-08-05T11:00:00Z"])
    updated_at: Optional[datetime] = Field(None, examples=["2026-08-05T15:00:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 5,
                "machine_id": 1,
                "incident_type": "High Temperature Spike",
                "description": "Spike in motor operating temperature above baseline limit.",
                "severity": "Medium",
                "incident_date": "2026-08-05",
                "status": "Resolved",
                "root_cause": "Cooling fan clogged with dust",
                "action_taken": "Cleaned radiator coils and tested airflow.",
                "created_at": "2026-08-05T11:00:00Z",
                "updated_at": "2026-08-05T15:00:00Z"
            }
        }
    )


# ==========================================================
# INVENTORY SCHEMAS
# ==========================================================

class InventoryBase(BaseModel):
    part_name: str = Field(..., examples=["High-Speed CNC Bearing"])
    category: Optional[str] = Field("Bearings", examples=["Bearings"])
    supplier: Optional[str] = Field("SKF Bearings", examples=["SKF Bearings"])
    quantity: Optional[int] = Field(18, examples=[18])
    minimum_stock: Optional[int] = Field(5, examples=[5])
    unit_cost: Optional[float] = Field(4500.0, examples=[4500.0])
    unit: Optional[str] = Field("Pcs", examples=["Pcs"])
    status: Optional[str] = Field("Available", examples=["Available"])


class InventoryCreate(InventoryBase):
    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "part_name": "High-Speed CNC Bearing",
                "category": "Bearings",
                "supplier": "SKF Bearings",
                "quantity": 18,
                "minimum_stock": 5,
                "unit_cost": 4500.0,
                "unit": "Pcs",
                "status": "Available"
            }
        }
    )


class InventoryUpdate(BaseModel):
    part_name: Optional[str] = Field(None, examples=["High-Speed CNC Bearing"])
    category: Optional[str] = Field(None, examples=["Bearings"])
    supplier: Optional[str] = Field(None, examples=["SKF Bearings"])
    quantity: Optional[int] = Field(None, examples=[25])
    minimum_stock: Optional[int] = Field(None, examples=[5])
    unit_cost: Optional[float] = Field(None, examples=[4600.0])
    unit: Optional[str] = Field(None, examples=["Pcs"])
    status: Optional[str] = Field(None, examples=["Available"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "quantity": 25,
                "unit_cost": 4600.0,
                "status": "Available"
            }
        }
    )


class InventoryResponse(InventoryBase):
    id: int = Field(..., examples=[1])
    created_at: Optional[datetime] = Field(None, examples=["2026-08-11T09:00:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "part_name": "High-Speed CNC Bearing",
                "category": "Bearings",
                "supplier": "SKF Bearings",
                "quantity": 18,
                "minimum_stock": 5,
                "unit_cost": 4500.0,
                "unit": "Pcs",
                "status": "Available",
                "created_at": "2026-08-11T09:00:00Z"
            }
        }
    )


# ==========================================================
# NOTIFICATION SCHEMAS
# ==========================================================

class NotificationResponse(BaseModel):
    id: int = Field(..., examples=[1])
    machine_id: int = Field(..., examples=[1])
    title: str = Field(..., examples=["High Temperature Warning"])
    message: Optional[str] = Field(None, examples=["Machine detected operating 15°C above baseline threshold."])
    priority: Optional[str] = Field("Warning", examples=["Warning"])
    is_read: bool = Field(False, examples=[False])
    created_at: Optional[datetime] = Field(None, examples=["2026-08-11T09:15:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "machine_id": 1,
                "title": "High Temperature Warning",
                "message": "Machine detected operating 15°C above baseline threshold.",
                "priority": "Warning",
                "is_read": False,
                "created_at": "2026-08-11T09:15:00Z"
            }
        }
    )


# ==========================================================
# USER SCHEMAS
# ==========================================================

class UserBase(BaseModel):
    name: str = Field(..., examples=["Factory Admin"])
    email: str = Field(..., examples=["admin@factoryops.com"])
    role: Optional[str] = Field("Admin", examples=["Admin"])


class UserCreate(UserBase):
    password: str = Field(..., examples=["admin123"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "name": "Factory Admin",
                "email": "admin@factoryops.com",
                "password": "admin123",
                "role": "Admin"
            }
        }
    )


class UserLogin(BaseModel):
    email: str = Field(..., examples=["admin@factoryops.com"])
    password: str = Field(..., examples=["admin123"])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "email": "admin@factoryops.com",
                "password": "admin123"
            }
        }
    )


class UserResponse(UserBase):
    id: int = Field(..., examples=[1])
    created_at: Optional[datetime] = Field(None, examples=["2026-08-11T09:00:00Z"])

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "example": {
                "id": 1,
                "name": "Factory Admin",
                "email": "admin@factoryops.com",
                "role": "Admin",
                "created_at": "2026-08-11T09:00:00Z"
            }
        }
    )


class LoginResponse(BaseModel):
    message: str = Field(..., examples=["Login successful"])
    user: UserResponse

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "message": "Login successful",
                "user": {
                    "id": 1,
                    "name": "Factory Admin",
                    "email": "admin@factoryops.com",
                    "role": "Admin",
                    "created_at": "2026-08-11T09:00:00Z"
                }
            }
        }
    )


# ==========================================================
# DASHBOARD / ANALYTICS SCHEMAS
# ==========================================================

class DashboardStatsResponse(BaseModel):
    total_machines: int = Field(..., examples=[50])
    running_machines: int = Field(..., examples=[35])
    maintenance_machines: int = Field(..., examples=[10])
    idle_machines: int = Field(..., examples=[5])
    average_health_score: float = Field(..., examples=[88.5])
    high_risk_machines_count: int = Field(..., examples=[3])
    open_incidents_count: int = Field(..., examples=[4])
    low_stock_parts_count: int = Field(..., examples=[2])
    unread_notifications_count: int = Field(..., examples=[5])

    model_config = ConfigDict(
        json_schema_extra={
            "example": {
                "total_machines": 50,
                "running_machines": 35,
                "maintenance_machines": 10,
                "idle_machines": 5,
                "average_health_score": 88.5,
                "high_risk_machines_count": 3,
                "open_incidents_count": 4,
                "low_stock_parts_count": 2,
                "unread_notifications_count": 5
            }
        }
    )