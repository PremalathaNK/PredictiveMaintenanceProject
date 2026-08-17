"""
===========================================================
Maintenance Seeder
-----------------------------------------------------------
Generates maintenance history for machines.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

import random
from datetime import date, timedelta

from backend.models.machine import Machine
from backend.models.user import User
from backend.models.maintenance import Maintenance


# ==========================================================
# SAMPLE DATA
# ==========================================================

MAINTENANCE_TYPES = [

    "Routine Inspection",
    "Oil Change",
    "Bearing Replacement",
    "Motor Inspection",
    "Belt Replacement",
    "Calibration",
    "Coolant Replacement",
    "Filter Cleaning"

]

STATUS = [

    "Completed",
    "Scheduled",
    "Pending"

]


# ==========================================================
# SEED FUNCTION
# ==========================================================

def seed_maintenance(db):
    """
    Generate maintenance history
    for every machine idempotently.
    """

    machines = db.query(Machine).all()

    engineers = db.query(User).filter(
        User.role == "Maintenance Engineer"
    ).all()
    
    engineer_names = [e.name for e in engineers] if engineers else ["Rahul Sharma", "Anita Singh"]

    total_records = 0

    for machine in machines:
        existing_count = db.query(Maintenance).filter(Maintenance.machine_id == machine.id).count()
        if existing_count >= 4:
            continue

        # Generate 4 maintenance records
        for _ in range(4):

            maintenance_type = random.choice(MAINTENANCE_TYPES)

            maintenance_date = (
                date.today()
                - timedelta(days=random.randint(1, 180))
            )

            next_due = (
                maintenance_date
                + timedelta(days=random.randint(30, 90))
            )

            record = Maintenance(

                machine_id=machine.id,

                maintenance_type=maintenance_type,

                description=f"{maintenance_type} performed successfully.",

                maintenance_date=maintenance_date,

                performed_by=random.choice(engineer_names),

                cost=round(
                    random.uniform(1000, 20000),
                    2
                ),

                next_due_date=next_due,

                status=random.choice(STATUS)

            )

            db.add(record)

            total_records += 1

    db.commit()

    print(f"✅ Maintenance inserted : {total_records}")