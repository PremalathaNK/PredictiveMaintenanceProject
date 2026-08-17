"""
===========================================================
Inventory Model
-----------------------------------------------------------
Stores spare parts and consumables used for machine
maintenance.

Examples:
- Bearings
- Motors
- Belts
- Hydraulic Oil
- Filters
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from backend.database import Base


# ==========================================================
# INVENTORY TABLE
# ==========================================================

class Inventory(Base):
    """
    Stores inventory information for spare parts.
    """

    __tablename__ = "inventory"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Part Details
    part_name = Column(String, nullable=False)

    category = Column(String)

    supplier = Column(String)

    quantity = Column(Integer, default=0)

    minimum_stock = Column(Integer, default=5)

    unit_cost = Column(Float)

    unit = Column(String)

    # Availability
    status = Column(String, default="Available")

    # Record Created Time
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )