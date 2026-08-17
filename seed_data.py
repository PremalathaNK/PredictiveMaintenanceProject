"""
===========================================================
Database Seeder
-----------------------------------------------------------
Runs all seeders and populates the database cleanly.
===========================================================
"""

import sys
# Configure UTF-8 output encoding for Windows terminal compatibility
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

# ==========================================================
# IMPORTS
# ==========================================================

from backend.seeders.database import SessionLocal
from backend.seeders.users import seed_users
from backend.seeders.machines import seed_machines
from backend.seeders.sensors import seed_sensor_readings
from backend.seeders.predictions import seed_predictions
from backend.seeders.maintenance import seed_maintenance
from backend.seeders.incidents import seed_incidents
from backend.seeders.inventory import seed_inventory
from backend.seeders.notifications import seed_notifications


# ==========================================================
# MAIN
# ==========================================================

def main():

    db = SessionLocal()

    try:

        print("=" * 50)
        print("Starting Database Seeding")
        print("=" * 50)

        seed_users(db)
        seed_machines(db)
        seed_sensor_readings(db)
        seed_predictions(db)
        seed_maintenance(db)
        seed_incidents(db)
        seed_inventory(db)
        seed_notifications(db)
        
        print("=" * 50)
        print("Database Seeding Completed Successfully")
        print("=" * 50)

    finally:

        db.close()


if __name__ == "__main__":
    main()