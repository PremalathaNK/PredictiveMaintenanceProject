"""
===========================================================
Machine Seeder
-----------------------------------------------------------
Creates sample machines for the factory.
===========================================================
"""

import random
from datetime import date, timedelta

from backend.models.machine import Machine
from backend.config.factory_layout import FACTORY_LAYOUT


def seed_machines(db):
    """
    Creates 50 factory machines idempotently.
    """

    machine_count = 50

    statuses = [
        "Running",
        "Idle",
        "Maintenance"
    ]

    manufacturers = [
        "Siemens",
        "ABB",
        "Bosch",
        "Fanuc",
        "Mitsubishi"
    ]

    machine_number = 1
    inserted_count = 0

    for location, machine_types in FACTORY_LAYOUT.items():

        for machine_type in machine_types:

            # Create 5 machines of each type
            for _ in range(5):
                code = f"M{machine_number:03}"
                existing = db.query(Machine).filter(Machine.machine_code == code).first()
                if not existing:
                    machine = Machine(
                        machine_code=code,
                        machine_name=f"{machine_type} {machine_number}",
                        machine_type=machine_type,
                        location=location,
                        manufacturer=random.choice(manufacturers),
                        installation_date=date.today() - timedelta(days=random.randint(500, 2500)),
                        last_service_date=date.today() - timedelta(days=random.randint(1, 180)),
                        status=random.choice(statuses)
                    )
                    db.add(machine)
                    inserted_count += 1

                machine_number += 1

    db.commit()

    print(f"✅ Machines checked/inserted: {inserted_count} new machines.")