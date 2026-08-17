"""
===========================================================
Predictions Seeder
-----------------------------------------------------------
Generates AI health predictions for all machines using the
prediction_engine service.
===========================================================
"""

from backend.models.machine import Machine
from backend.models.prediction import Prediction
from backend.services.prediction_engine import analyze_machine


def seed_predictions(db):
    """
    Generates initial AI predictions for all factory machines idempotently.
    """
    machines = db.query(Machine).all()
    total_records = 0

    for machine in machines:
        existing = db.query(Prediction).filter(Prediction.machine_id == machine.id).first()
        if existing:
            continue
            
        analyze_machine(db, machine.id)
        total_records += 1

    print(f"✅ Predictions inserted : {total_records}")
