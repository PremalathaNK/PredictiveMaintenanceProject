"""
===========================================================
User Model
-----------------------------------------------------------
This table stores information about users who access
the Predictive Maintenance System.

Types of users:
1. Admin
2. Maintenance Engineer
3. Machine Operator

Currently this table is simple.

Later it can be extended for authentication and login.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime
from datetime import datetime

from backend.database import Base


# ==========================================================
# USER TABLE
# ==========================================================

class User(Base):
    """
    Represents a user of the system.
    """

    __tablename__ = "users"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # User's full name
    name = Column(String, nullable=False)

    # Email address
    email = Column(String, unique=True, nullable=False)

    # Password
    # NOTE :
    # For now we store it as plain text.
    # Later we will hash it using bcrypt.
    password = Column(String, nullable=False)

    # User role
    # Examples:
    # Admin
    # Engineer
    # Operator
    role = Column(String, default="Operator")
    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )