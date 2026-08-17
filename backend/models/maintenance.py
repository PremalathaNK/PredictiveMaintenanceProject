"""
===========================================================
Maintenance Model
-----------------------------------------------------------
This table stores all maintenance activities performed
on factory machines.

Examples:
- Oil Change
- Bearing Replacement
- Motor Inspection
- Belt Replacement

Each maintenance record belongs to one machine.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

# pyrefly: ignore [missing-import]
from sqlalchemy import Column

from sqlalchemy import Integer
# pyrefly: ignore [missing-import]
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import Date
from sqlalchemy import ForeignKey
from sqlalchemy import DateTime
from datetime import datetime
from sqlalchemy.orm import relationship

from backend.database import Base


# ==========================================================
# MAINTENANCE TABLE
# ==========================================================

class Maintenance(Base):
    """
    Stores maintenance records for machines.
    """

    __tablename__ = "maintenance"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # ------------------------------------------------------
    # Foreign Key
    # ------------------------------------------------------

    # Machine on which maintenance was performed
    machine_id = Column(
        Integer,
        ForeignKey("machines.id"),
        nullable=False
    )

    # ------------------------------------------------------
    # Maintenance Details
    # ------------------------------------------------------

    # Preventive / Corrective / Emergency
    maintenance_type = Column(String)

    # Example:
    # Bearing Replacement
    # Oil Change
    # Motor Inspection
    description = Column(String)

    # Maintenance date
    maintenance_date = Column(Date)

    # Engineer responsible
    performed_by = Column(String)

    # Cost in INR
    cost = Column(Float)

    # Next scheduled maintenance
    next_due_date = Column(Date)

    # Maintenance status
    # Completed / Scheduled / Pending
    status = Column(String, default="Completed")

    # Record creation time
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    # Last updated time
    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    machine = relationship(
        "Machine",
        back_populates="maintenance_records"
    )