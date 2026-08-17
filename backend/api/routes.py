"""
===========================================================
FactoryOps REST API Routes
-----------------------------------------------------------
Contains API endpoints for:
- Analytics & Dashboard
- Machines Management
- Sensor Data Ingestion & Live Simulation
- AI Predictions & Health Evaluation
- Maintenance Management
- Incident Reporting
- Spare Parts Inventory
- Notifications & Alerts
- User Management & Authentication
===========================================================
"""

from typing import List, Optional
from datetime import datetime, date
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy import func

from backend.database import get_db
from backend.models.machine import Machine
from backend.models.sensor import SensorReading
from backend.models.prediction import Prediction
from backend.models.maintenance import Maintenance
from backend.models.incident import Incident
from backend.models.inventory import Inventory
from backend.models.notification import Notification
from backend.models.user import User

from backend.services.prediction_engine import analyze_machine, predict_health_and_risk
from backend.config.machine_profiles import MACHINE_PROFILES
from backend.utils.random_generator import generate_value, generate_anomaly

from backend.schemas.responses import (
    MachineResponse, MachineCreate, MachineUpdate,
    SensorReadingResponse, SensorReadingCreate,
    PredictionResponse,
    MaintenanceResponse, MaintenanceCreate, MaintenanceUpdate,
    IncidentResponse, IncidentCreate, IncidentUpdate,
    InventoryResponse, InventoryCreate, InventoryUpdate,
    NotificationResponse,
    UserResponse, UserCreate, UserLogin, LoginResponse,
    DashboardStatsResponse
)

router = APIRouter(prefix="/api")


# ==========================================================
# 1. ANALYTICS & DASHBOARD
# ==========================================================

@router.get("/analytics/dashboard", response_model=DashboardStatsResponse, tags=["Analytics"])
def get_dashboard_stats(db: Session = Depends(get_db)):
    """
    Returns high-level KPI metrics for the entire factory dashboard.
    """
    total_machines = db.query(Machine).count()
    running_machines = db.query(Machine).filter(Machine.status == "Running").count()
    maintenance_machines = db.query(Machine).filter(Machine.status == "Maintenance").count()
    idle_machines = db.query(Machine).filter(Machine.status == "Idle").count()

    # Get latest predictions health score average
    avg_health = db.query(func.avg(Prediction.health_score)).scalar() or 85.0
    high_risk_count = db.query(Prediction).filter(Prediction.risk_level.in_(["High", "Critical"])).count()
    open_incidents = db.query(Incident).filter(Incident.status != "Resolved").count()
    low_stock = db.query(Inventory).filter(Inventory.quantity <= Inventory.minimum_stock).count()
    unread_notifs = db.query(Notification).filter(Notification.is_read == False).count()

    return {
        "total_machines": total_machines,
        "running_machines": running_machines,
        "maintenance_machines": maintenance_machines,
        "idle_machines": idle_machines,
        "average_health_score": round(float(avg_health), 1),
        "high_risk_machines_count": high_risk_count,
        "open_incidents_count": open_incidents,
        "low_stock_parts_count": low_stock,
        "unread_notifications_count": unread_notifs
    }


# ==========================================================
# 2. MACHINES API
# ==========================================================

@router.get("/machines", response_model=List[MachineResponse], tags=["Machines"])
def list_machines(
    status: Optional[str] = None,
    location: Optional[str] = None,
    machine_type: Optional[str] = None,
    search: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    List all factory machines with optional filters.
    """
    query = db.query(Machine)
    if status:
        query = query.filter(Machine.status == status)
    if location:
        query = query.filter(Machine.location == location)
    if machine_type:
        query = query.filter(Machine.machine_type == machine_type)
    if search:
        query = query.filter(
            (Machine.machine_name.ilike(f"%{search}%")) |
            (Machine.machine_code.ilike(f"%{search}%"))
        )
    return query.order_by(Machine.id).all()


@router.post("/machines", response_model=MachineResponse, status_code=status.HTTP_201_CREATED, tags=["Machines"])
def create_machine(machine_in: MachineCreate, db: Session = Depends(get_db)):
    """
    Create a new machine.
    """
    existing = db.query(Machine).filter(Machine.machine_code == machine_in.machine_code).first()
    if existing:
        raise HTTPException(status_code=400, detail=f"Machine code '{machine_in.machine_code}' already exists.")

    machine = Machine(**machine_in.model_dump())
    db.add(machine)
    db.commit()
    db.refresh(machine)
    
    # Auto analyze baseline prediction
    # pyrefly: ignore [bad-argument-type]
    analyze_machine(db, machine.id)
    
    return machine


@router.get("/machines/{machine_id}", response_model=MachineResponse, tags=["Machines"])
def get_machine(machine_id: int, db: Session = Depends(get_db)):
    """
    Get machine by ID.
    """
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")
    return machine


@router.put("/machines/{machine_id}", response_model=MachineResponse, tags=["Machines"])
def update_machine(machine_id: int, machine_in: MachineUpdate, db: Session = Depends(get_db)):
    """
    Update machine details.
    """
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")

    update_data = machine_in.model_dump(exclude_unset=True)
    for field, val in update_data.items():
        setattr(machine, field, val)

    db.commit()
    db.refresh(machine)
    return machine


@router.delete("/machines/{machine_id}", tags=["Machines"])
def delete_machine(machine_id: int, db: Session = Depends(get_db)):
    """
    Delete a machine record.
    """
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")

    db.delete(machine)
    db.commit()
    return {"message": f"Machine ID {machine_id} deleted successfully."}


# ==========================================================
# 3. SENSOR READINGS & SIMULATION API
# ==========================================================

@router.get("/sensors", response_model=List[SensorReadingResponse], tags=["Sensors"])
def list_sensor_readings(
    machine_id: Optional[int] = None,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """
    Get sensor readings history.
    """
    query = db.query(SensorReading)
    if machine_id:
        query = query.filter(SensorReading.machine_id == machine_id)
    return query.order_by(SensorReading.timestamp.desc()).limit(limit).all()


@router.get("/sensors/machine/{machine_id}/latest", response_model=SensorReadingResponse, tags=["Sensors"])
def get_latest_sensor_reading(machine_id: int, db: Session = Depends(get_db)):
    """
    Get the most recent sensor reading for a machine.
    """
    reading = (
        db.query(SensorReading)
        .filter(SensorReading.machine_id == machine_id)
        .order_by(SensorReading.timestamp.desc())
        .first()
    )
    if not reading:
        raise HTTPException(status_code=404, detail="No sensor readings found for this machine.")
    return reading


@router.post("/sensors", response_model=SensorReadingResponse, status_code=status.HTTP_201_CREATED, tags=["Sensors"])
def ingest_sensor_reading(reading_in: SensorReadingCreate, db: Session = Depends(get_db)):
    """
    Ingest a new sensor reading. Auto-evaluates anomalies and triggers prediction engine analysis!
    """
    machine = db.query(Machine).filter(Machine.id == reading_in.machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")

    # Determine if anomaly exists based on profile
    reading_dict = reading_in.model_dump()
    # pyrefly: ignore [no-matching-overload]
    profile = MACHINE_PROFILES.get(machine.machine_type, MACHINE_PROFILES["CNC Machine"])
    
    anomaly_flag = False
    for metric, (min_val, max_val) in profile.items():
        val = reading_dict.get(metric)
        if val is not None and (val < min_val or val > max_val):
            anomaly_flag = True
            break

    reading = SensorReading(
        **reading_in.model_dump(),
        anomaly_flag=anomaly_flag,
        timestamp=datetime.utcnow()
    )
    db.add(reading)
    db.commit()
    db.refresh(reading)

    # Trigger automatic prediction re-calculation
    # pyrefly: ignore [bad-argument-type]
    analyze_machine(db, machine.id)

    return reading


@router.post("/sensors/simulate/{machine_id}", response_model=SensorReadingResponse, tags=["Sensors"])
def simulate_live_sensor(machine_id: int, db: Session = Depends(get_db)):
    """
    Simulates a live IoT sensor data packet for a machine.
    """
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")

    # pyrefly: ignore [no-matching-overload]
    profile = MACHINE_PROFILES.get(machine.machine_type, MACHINE_PROFILES["CNC Machine"])
    anomaly = generate_anomaly(probability=0.20)  # 20% chance of anomaly in simulation

    reading = SensorReading(
        machine_id=machine.id,
        temperature=generate_value(profile["temperature"], anomaly),
        pressure=generate_value(profile["pressure"], anomaly),
        vibration=generate_value(profile["vibration"], anomaly),
        current=generate_value(profile["current"], anomaly),
        rpm=generate_value(profile["rpm"], anomaly, decimal_places=0),
        humidity=generate_value(profile["humidity"], anomaly),
        voltage=generate_value(profile["voltage"], anomaly),
        anomaly_flag=anomaly,
        timestamp=datetime.utcnow()
    )
    db.add(reading)
    db.commit()
    db.refresh(reading)

    # Re-evaluate machine predictions
    # pyrefly: ignore [bad-argument-type]
    analyze_machine(db, machine.id)

    return reading


# ==========================================================
# 4. PREDICTIONS API
# ==========================================================

@router.get("/predictions", response_model=List[PredictionResponse], tags=["Predictions"])
def list_predictions(
    machine_id: Optional[int] = None,
    risk_level: Optional[str] = None,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """
    List AI predictions across machines.
    """
    query = db.query(Prediction)
    if machine_id:
        query = query.filter(Prediction.machine_id == machine_id)
    if risk_level:
        query = query.filter(Prediction.risk_level == risk_level)
    return query.order_by(Prediction.prediction_time.desc()).limit(limit).all()


@router.get("/predictions/machine/{machine_id}/latest", response_model=PredictionResponse, tags=["Predictions"])
def get_latest_prediction(machine_id: int, db: Session = Depends(get_db)):
    """
    Get latest AI prediction for a specific machine.
    """
    pred = (
        db.query(Prediction)
        .filter(Prediction.machine_id == machine_id)
        .order_by(Prediction.prediction_time.desc())
        .first()
    )
    if not pred:
        # Generate on the fly
        pred = analyze_machine(db, machine_id)
    return pred


@router.post("/predictions/analyze/{machine_id}", response_model=PredictionResponse, tags=["Predictions"])
def trigger_machine_analysis(machine_id: int, db: Session = Depends(get_db)):
    """
    Manually trigger AI health evaluation & risk prediction for a machine.
    """
    try:
        prediction = analyze_machine(db, machine_id)
        return prediction
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


# ==========================================================
# 5. MAINTENANCE API
# ==========================================================

@router.get("/maintenance", response_model=List[MaintenanceResponse], tags=["Maintenance"])
def list_maintenance(
    machine_id: Optional[int] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    List maintenance activities.
    """
    query = db.query(Maintenance)
    if machine_id:
        query = query.filter(Maintenance.machine_id == machine_id)
    if status:
        query = query.filter(Maintenance.status == status)
    return query.order_by(Maintenance.maintenance_date.desc()).all()


@router.post("/maintenance", response_model=MaintenanceResponse, status_code=status.HTTP_201_CREATED, tags=["Maintenance"])
def create_maintenance(maint_in: MaintenanceCreate, db: Session = Depends(get_db)):
    """
    Schedule or log a maintenance task.
    """
    machine = db.query(Machine).filter(Machine.id == maint_in.machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")

    maint = Maintenance(**maint_in.model_dump())
    if not maint.maintenance_date:
        # pyrefly: ignore [bad-assignment]
        maint.maintenance_date = date.today()

    db.add(maint)
    db.commit()
    db.refresh(maint)

    # If maintenance is scheduled/in-progress, update machine status if requested
    if maint.status == "In Progress":
        # pyrefly: ignore [bad-assignment]
        machine.status = "Maintenance"
        db.commit()

    return maint


@router.put("/maintenance/{maintenance_id}", response_model=MaintenanceResponse, tags=["Maintenance"])
def update_maintenance(maintenance_id: int, maint_in: MaintenanceUpdate, db: Session = Depends(get_db)):
    """
    Update maintenance record status or details.
    """
    maint = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not maint:
        raise HTTPException(status_code=404, detail="Maintenance record not found")

    update_data = maint_in.model_dump(exclude_unset=True)
    for field, val in update_data.items():
        setattr(maint, field, val)

    # pyrefly: ignore [bad-assignment]
    maint.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(maint)

    # If completed, update machine status back to Running & update last_service_date
    if maint.status == "Completed":
        machine = db.query(Machine).filter(Machine.id == maint.machine_id).first()
        if machine:
            # pyrefly: ignore [bad-assignment]
            machine.status = "Running"
            # pyrefly: ignore [bad-assignment]
            machine.last_service_date = maint.maintenance_date or date.today()
            db.commit()

    return maint


@router.delete("/maintenance/{maintenance_id}", tags=["Maintenance"])
def delete_maintenance(maintenance_id: int, db: Session = Depends(get_db)):
    """
    Delete a maintenance record.
    """
    maint = db.query(Maintenance).filter(Maintenance.id == maintenance_id).first()
    if not maint:
        raise HTTPException(status_code=404, detail="Maintenance record not found")

    db.delete(maint)
    db.commit()
    return {"message": f"Maintenance record ID {maintenance_id} deleted."}


# ==========================================================
# 6. INCIDENTS API
# ==========================================================

@router.get("/incidents", response_model=List[IncidentResponse], tags=["Incidents"])
def list_incidents(
    machine_id: Optional[int] = None,
    severity: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    List machine incidents and breakdown reports.
    """
    query = db.query(Incident)
    if machine_id:
        query = query.filter(Incident.machine_id == machine_id)
    if severity:
        query = query.filter(Incident.severity == severity)
    if status:
        query = query.filter(Incident.status == status)
    return query.order_by(Incident.created_at.desc()).all()


@router.post("/incidents", response_model=IncidentResponse, status_code=status.HTTP_201_CREATED, tags=["Incidents"])
def report_incident(inc_in: IncidentCreate, db: Session = Depends(get_db)):
    """
    Report a new machine incident/breakdown.
    """
    machine = db.query(Machine).filter(Machine.id == inc_in.machine_id).first()
    if not machine:
        raise HTTPException(status_code=404, detail="Machine not found")

    incident = Incident(**inc_in.model_dump())
    if not incident.incident_date:
        # pyrefly: ignore [bad-assignment]
        incident.incident_date = date.today()

    db.add(incident)
    db.commit()
    db.refresh(incident)

    # Generate alert notification
    notif = Notification(
        machine_id=machine.id,
        title=f"Incident Reported: {incident.incident_type}",
        message=f"Machine {machine.machine_code} reported incident '{incident.incident_type}' (Severity: {incident.severity}).",
        priority="Critical" if incident.severity in ["High", "Critical"] else "Warning",
        is_read=False
    )
    db.add(notif)
    db.commit()

    return incident


@router.put("/incidents/{incident_id}", response_model=IncidentResponse, tags=["Incidents"])
def update_incident(incident_id: int, inc_in: IncidentUpdate, db: Session = Depends(get_db)):
    """
    Update incident status or resolution actions.
    """
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")

    update_data = inc_in.model_dump(exclude_unset=True)
    for field, val in update_data.items():
        setattr(incident, field, val)

    # pyrefly: ignore [bad-assignment]
    incident.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(incident)
    return incident


@router.delete("/incidents/{incident_id}", tags=["Incidents"])
def delete_incident(incident_id: int, db: Session = Depends(get_db)):
    """
    Delete an incident record.
    """
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")

    db.delete(incident)
    db.commit()
    return {"message": f"Incident ID {incident_id} deleted."}


# ==========================================================
# 7. INVENTORY API
# ==========================================================

@router.get("/inventory", response_model=List[InventoryResponse], tags=["Inventory"])
def list_inventory(
    category: Optional[str] = None,
    low_stock_only: bool = False,
    db: Session = Depends(get_db)
):
    """
    List spare parts inventory.
    """
    query = db.query(Inventory)
    if category:
        query = query.filter(Inventory.category == category)
    if low_stock_only:
        query = query.filter(Inventory.quantity <= Inventory.minimum_stock)
    return query.order_by(Inventory.part_name).all()


@router.post("/inventory", response_model=InventoryResponse, status_code=status.HTTP_201_CREATED, tags=["Inventory"])
def add_inventory_part(inv_in: InventoryCreate, db: Session = Depends(get_db)):
    """
    Add a new spare part to inventory.
    """
    part = Inventory(**inv_in.model_dump())
    if part.quantity <= part.minimum_stock:
        # pyrefly: ignore [bad-assignment]
        part.status = "Low Stock"
    else:
        # pyrefly: ignore [bad-assignment]
        part.status = "Available"

    db.add(part)
    db.commit()
    db.refresh(part)
    return part


@router.put("/inventory/{part_id}", response_model=InventoryResponse, tags=["Inventory"])
def update_inventory_part(part_id: int, inv_in: InventoryUpdate, db: Session = Depends(get_db)):
    """
    Update stock levels or spare part details.
    """
    part = db.query(Inventory).filter(Inventory.id == part_id).first()
    if not part:
        raise HTTPException(status_code=404, detail="Spare part not found")

    update_data = inv_in.model_dump(exclude_unset=True)
    for field, val in update_data.items():
        setattr(part, field, val)

    if part.quantity <= part.minimum_stock:
        # pyrefly: ignore [bad-assignment]
        part.status = "Low Stock"
    else:
        # pyrefly: ignore [bad-assignment]
        part.status = "Available"

    db.commit()
    db.refresh(part)
    return part


@router.delete("/inventory/{part_id}", tags=["Inventory"])
def delete_inventory_part(part_id: int, db: Session = Depends(get_db)):
    """
    Delete a spare part from inventory.
    """
    part = db.query(Inventory).filter(Inventory.id == part_id).first()
    if not part:
        raise HTTPException(status_code=404, detail="Spare part not found")

    db.delete(part)
    db.commit()
    return {"message": f"Spare part ID {part_id} deleted."}


# ==========================================================
# 8. NOTIFICATIONS API
# ==========================================================

@router.get("/notifications", response_model=List[NotificationResponse], tags=["Notifications"])
def list_notifications(
    unread_only: bool = False,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """
    List alerts and system notifications.
    """
    query = db.query(Notification)
    if unread_only:
        query = query.filter(Notification.is_read == False)
    return query.order_by(Notification.created_at.desc()).limit(limit).all()


@router.put("/notifications/{notification_id}/read", response_model=NotificationResponse, tags=["Notifications"])
def mark_notification_read(notification_id: int, db: Session = Depends(get_db)):
    """
    Mark notification as read.
    """
    notif = db.query(Notification).filter(Notification.id == notification_id).first()
    if not notif:
        raise HTTPException(status_code=404, detail="Notification not found")

    # pyrefly: ignore [bad-assignment]
    notif.is_read = True
    db.commit()
    db.refresh(notif)
    return notif


@router.put("/notifications/read-all", tags=["Notifications"])
def mark_all_notifications_read(db: Session = Depends(get_db)):
    """
    Mark all notifications as read.
    """
    db.query(Notification).filter(Notification.is_read == False).update({"is_read": True})
    db.commit()
    return {"message": "All notifications marked as read."}


# ==========================================================
# 9. USER & AUTHENTICATION API
# ==========================================================

@router.get("/users", response_model=List[UserResponse], tags=["Users"])
def list_users(db: Session = Depends(get_db)):
    """
    List system users.
    """
    return db.query(User).order_by(User.id).all()


@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED, tags=["Users"])
def create_user(user_in: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.
    """
    existing = db.query(User).filter(User.email == user_in.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="User with this email already exists.")

    user = User(**user_in.model_dump())
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.post("/users/login", response_model=LoginResponse, tags=["Users"])
def login_user(login_in: UserLogin, db: Session = Depends(get_db)):
    """
    Authenticate user login credentials.
    """
    user = db.query(User).filter(User.email == login_in.email).first()
    if not user or user.password != login_in.password:
        raise HTTPException(status_code=401, detail="Invalid email or password.")

    return {
        "message": "Login successful",
        "user": user
    }
