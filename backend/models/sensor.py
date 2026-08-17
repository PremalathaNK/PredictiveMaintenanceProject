"""
===========================================================
Sensor Reading Model
-----------------------------------------------------------
This table stores all sensor values received from machines.

Each machine can generate thousands of sensor readings.

Example:

Machine M001

Temperature : 74°C
Vibration   : 3.8 mm/s
Pressure    : 106 PSI
Current     : 7.9 A
RPM          : 1450

These readings will later be used for:

✔ Machine Health Score
✔ Anomaly Detection
✔ Failure Prediction
✔ Dashboard Charts
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from sqlalchemy import Boolean

from backend.database import Base


# ==========================================================
# SENSOR READINGS TABLE
# ==========================================================

class SensorReading(Base):
    """
    Stores sensor readings collected from factory machines.
    """

    __tablename__ = "sensor_readings"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # ======================================================
    # FOREIGN KEY
    # ======================================================

    # This reading belongs to one machine.
    machine_id = Column(
        Integer,
        ForeignKey("machines.id"),
        nullable=False
    )

    # ======================================================
    # SENSOR VALUES
    # ======================================================

    temperature = Column(Float)

    vibration = Column(Float)

    pressure = Column(Float)

    current = Column(Float)

    rpm = Column(Float)

    humidity = Column(Float)

    voltage = Column(Float)

    # ======================================================
    # TIMESTAMP
    # ======================================================
# Indicates whether this reading is abnormal
    anomaly_flag = Column(
        Boolean,
        default=False
    )
    # Automatically stores the current date & time
    timestamp = Column(
        DateTime,
        default=datetime.utcnow
    )

    machine = relationship(
        "Machine",
        back_populates="sensor_readings"
    )