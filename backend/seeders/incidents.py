"""
===========================================================
Incident Seeder
-----------------------------------------------------------
Generates machine incidents for testing.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

import random
from datetime import date, timedelta

from backend.models.machine import Machine
from backend.models.incident import Incident


# ==========================================================
# SAMPLE DATA
# ==========================================================

INCIDENT_TYPES = [

    "High Temperature",
    "Bearing Failure",
    "Motor Failure",
    "Hydraulic Leak",
    "Pressure Spike",
    "High Vibration",
    "Power Failure",
    "Sensor Failure"

]

SEVERITY = [

    "Low",
    "Medium",
    "High",
    "Critical"

]

STATUS = [

    "Open",
    "In Progress",
    "Resolved"

]

ROOT_CAUSES = [

    "Wear and Tear",
    "Poor Lubrication",
    "Electrical Fault",
    "Operator Error",
    "Sensor Malfunction",
    "Overloading"

]

ACTIONS = [

    "Replaced Bearing",
    "Changed Motor",
    "Adjusted Pressure",
    "Lubricated Components",
    "Recalibrated Sensors",
    "Restarted Machine"

]


# ==========================================================
# MAIN FUNCTION
# ==========================================================

def seed_incidents(db):
    """
    Generate 2 incidents for every machine idempotently.
    """

    machines = db.query(Machine).all()

    total_records = 0

    for machine in machines:
        existing_count = db.query(Incident).filter(Incident.machine_id == machine.id).count()
        if existing_count >= 2:
            continue

        for _ in range(2):

            incident = Incident(

                machine_id=machine.id,

                incident_type=random.choice(INCIDENT_TYPES),

                description="Automatically generated sample incident.",

                severity=random.choice(SEVERITY),

                incident_date=date.today()
                - timedelta(days=random.randint(1, 120)),

                status=random.choice(STATUS),

                root_cause=random.choice(ROOT_CAUSES),

                action_taken=random.choice(ACTIONS)

            )

            db.add(incident)

            total_records += 1

    db.commit()

    print(f"✅ Incidents inserted : {total_records}")