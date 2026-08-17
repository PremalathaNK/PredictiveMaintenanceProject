"""
===========================================================
Sensor Reading Seeder
-----------------------------------------------------------
Generates realistic sensor readings for every machine.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

from datetime import datetime, timedelta

from backend.models.machine import Machine
from backend.models.sensor import SensorReading

from backend.config.machine_profiles import MACHINE_PROFILES

from backend.utils.random_generator import (
    generate_value,
    generate_anomaly
)


# ==========================================================
# FUNCTION
# ==========================================================

def seed_sensor_readings(db):
    """
    Generate 20 sensor readings for every machine idempotently.
    """

    machines = db.query(Machine).all()

    total_records = 0

    for machine in machines:
        existing_count = db.query(SensorReading).filter(SensorReading.machine_id == machine.id).count()
        if existing_count >= 20:
            continue

        profile = MACHINE_PROFILES.get(machine.machine_type, MACHINE_PROFILES["CNC Machine"])

        # Generate 20 readings
        for i in range(20):

            anomaly = generate_anomaly()

            reading = SensorReading(

                machine_id=machine.id,

                temperature=generate_value(
                    profile["temperature"],
                    anomaly
                ),

                pressure=generate_value(
                    profile["pressure"],
                    anomaly
                ),

                vibration=generate_value(
                    profile["vibration"],
                    anomaly
                ),

                current=generate_value(
                    profile["current"],
                    anomaly
                ),

                rpm=generate_value(
                    profile["rpm"],
                    anomaly,
                    decimal_places=0
                ),

                humidity=generate_value(
                    profile["humidity"],
                    anomaly
                ),

                voltage=generate_value(
                    profile["voltage"],
                    anomaly
                ),

                anomaly_flag=anomaly,

                timestamp=datetime.now() - timedelta(
                    minutes=(20 - i) * 10
                )

            )

            db.add(reading)

            total_records += 1

    db.commit()

    print(f"✅ Sensor Readings inserted: {total_records}")