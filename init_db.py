"""
===========================================================
Database Initialization
-----------------------------------------------------------
Purpose:
    Creates all database tables defined in our models.

When to Run:
    - First time setting up the project
    - After creating new models (during development)

Database:
    SQLite (factoryops.db)
===========================================================
"""

# ==========================================================
# IMPORT DATABASE ENGINE & BASE
# ==========================================================

import sys
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from backend.database import engine, Base


# ==========================================================
# IMPORT ALL MODELS
# ==========================================================
#
# IMPORTANT:
# SQLAlchemy only creates tables for models that have
# been imported.
#
# Even if we don't use these imports directly,
# they are REQUIRED.
#

from backend.models.machine import Machine
from backend.models.user import User
from backend.models.sensor import SensorReading
from backend.models.maintenance import Maintenance
from backend.models.incident import Incident
from backend.models.prediction import Prediction
from backend.models.inventory import Inventory
from backend.models.notification import Notification

# ==========================================================
# CREATE TABLES
# ==========================================================

def initialize_database():
    """
    Create all tables that inherit from Base.
    """

    Base.metadata.create_all(bind=engine)

    print("=" * 55)
    print("✅ Database created successfully!")
    print("Database Name : factoryops.db")
    print("Tables Created:")

    for table in Base.metadata.tables.keys():
      print(f"   • {table}")
    print("=" * 55)


# ==========================================================
# MAIN
# ==========================================================

if __name__ == "__main__":
    initialize_database()