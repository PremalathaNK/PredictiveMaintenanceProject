"""

===========================================================
Machine Model
-----------------------------------------------------------
This file defines the Machine table.

Each record represents one machine inside the factory.

Example:

Machine Code : M001
Machine Name : Hydraulic Press
Location     : Production Line A
Status       : Running

Every other table in our project
(Sensor, Maintenance, Prediction, Incident)
will be linked to this table.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

# SQLAlchemy column types
from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
# Import Base class from database.py
from backend.database import Base


# ==========================================================
# MACHINE TABLE
# ==========================================================

class Machine(Base):
    """
    Represents a machine in the factory.
    """

    # Table name inside SQLite
    __tablename__ = "machines"

    # ======================================================
    # PRIMARY KEY
    # ======================================================

    # Unique ID generated automatically
    id = Column(Integer, primary_key=True, index=True)

    # ======================================================
    # MACHINE DETAILS
    # ======================================================

    # Example: M001
    machine_code = Column(String, unique=True, nullable=False)

    # Example: CNC Machine
    machine_name = Column(String, nullable=False)

    # Example: Conveyor Belt
    machine_type = Column(String)

    # Example: Production Line A
    location = Column(String)

    # Example: Siemens
    manufacturer = Column(String)

    # Date of installation
    installation_date = Column(Date)

    # Last maintenance date
    last_service_date = Column(Date)

    # Running / Maintenance / Offline
    # Running / Maintenance / Offline
    status = Column(String, default="Running")

    # Total operating hours of the machine
    # Example: 3250 hours
    operating_hours = Column(Integer, default=0)
    # Date and time when this machine record was created
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    # ==========================================
    # Relationships
    # ==========================================

    sensor_readings = relationship(
        "SensorReading",
        back_populates="machine",
        cascade="all, delete-orphan"
    )

    maintenance_records = relationship(
        "Maintenance",
        back_populates="machine",
        cascade="all, delete-orphan"
    )

    incidents = relationship(
        "Incident",
        back_populates="machine",
        cascade="all, delete-orphan"
    )

    predictions = relationship(
        "Prediction",
        back_populates="machine",
        cascade="all, delete-orphan"
    )

    notifications = relationship(
        "Notification",
        back_populates="machine",
        cascade="all, delete-orphan"
    )