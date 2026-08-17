"""
===========================================================
Incident Model
-----------------------------------------------------------
Stores machine incidents, failures, and abnormal events.

Examples:
- Overheating
- High Vibration
- Hydraulic Leak
- Bearing Failure
- Motor Failure

Each incident belongs to one machine.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from datetime import datetime
from sqlalchemy.orm import relationship

from backend.database import Base


# ==========================================================
# INCIDENT TABLE
# ==========================================================

class Incident(Base):
    """
    Stores incidents related to machines.
    """

    __tablename__ = "incidents"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # ------------------------------------------------------
    # Foreign Key
    # ------------------------------------------------------

    machine_id = Column(
        Integer,
        ForeignKey("machines.id"),
        nullable=False
    )

    # ------------------------------------------------------
    # Incident Details
    # ------------------------------------------------------

    # Example:
    # Overheating
    # High Vibration
    # Pressure Spike
    incident_type = Column(String, nullable=False)

    # Short explanation
    description = Column(String)

    # Severity level
    # Low / Medium / High / Critical
    severity = Column(String)

    # Date of incident
    incident_date = Column(Date)

    # Current status
    # Open / In Progress / Resolved
    status = Column(String, default="Open")

    # Root cause identified by engineer
    root_cause = Column(String)

    # Corrective action taken
    action_taken = Column(String)

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    machine = relationship(
        "Machine",
        back_populates="incidents"
    )