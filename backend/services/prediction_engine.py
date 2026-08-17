"""
===========================================================
Prediction Engine Service
-----------------------------------------------------------
Analyzes sensor readings for a machine and predicts:
- Machine Health Score (0-100)
- Failure Probability (%)
- Risk Level (Low, Medium, High, Critical)
- Predicted Failure Type
- AI Maintenance Recommendations
===========================================================
"""

from datetime import datetime
from sqlalchemy.orm import Session

from backend.config.machine_profiles import MACHINE_PROFILES
from backend.models.machine import Machine
from backend.models.sensor import SensorReading
from backend.models.prediction import Prediction
from backend.models.notification import Notification


def calculate_sensor_deviations(machine_type: str, reading: dict) -> tuple[float, list[str]]:
    """
    Compares reading values against MACHINE_PROFILES thresholds.
    Returns (total_deviation_score, list_of_anomalous_metrics)
    """
    profile = MACHINE_PROFILES.get(machine_type, MACHINE_PROFILES["CNC Machine"])
    
    total_penalty = 0.0
    anomalous_metrics = []
    
    for metric, (min_val, max_val) in profile.items():
        val = reading.get(metric)
        if val is None:
            continue
            
        if val < min_val:
            diff = min_val - val
            range_span = max_val - min_val if max_val > min_val else 1.0
            ratio = diff / range_span
            total_penalty += ratio * 20.0
            anomalous_metrics.append(f"Low {metric} ({val})")
        elif val > max_val:
            diff = val - max_val
            range_span = max_val - min_val if max_val > min_val else 1.0
            ratio = diff / range_span
            total_penalty += ratio * 25.0
            anomalous_metrics.append(f"High {metric} ({val})")
            
    return total_penalty, anomalous_metrics


def predict_health_and_risk(machine_type: str, reading_data: dict) -> dict:
    """
    Generates prediction output based on sensor reading metrics.
    """
    penalty, anomalies = calculate_sensor_deviations(machine_type, reading_data)
    
    # Calculate health score (clamped 0 to 100)
    health_score = round(max(5.0, min(100.0, 100.0 - penalty)), 1)
    failure_prob = round(max(0.0, min(95.0, 100.0 - health_score)), 1)
    
    # Determine risk level
    if health_score >= 80:
        risk_level = "Low"
    elif health_score >= 60:
        risk_level = "Medium"
    elif health_score >= 40:
        risk_level = "High"
    else:
        risk_level = "Critical"
        
    # Determine failure type and recommendation
    if not anomalies:
        predicted_failure = "Normal Operation"
        recommendation = "All parameters are within normal limits. Continue routine monitoring."
    else:
        # Determine main culprit based on anomalies
        anom_str = ", ".join(anomalies[:3])
        if any("temperature" in a.lower() for a in anomalies):
            predicted_failure = "Overheating & Thermal Degradation"
            recommendation = f"Check coolant flow and radiator fans. Identified issues: {anom_str}."
        elif any("vibration" in a.lower() for a in anomalies):
            predicted_failure = "Bearing Wear & Mechanical Unbalance"
            recommendation = f"Inspect mechanical bearings and mounting alignment. Identified issues: {anom_str}."
        elif any("pressure" in a.lower() for a in anomalies):
            predicted_failure = "Hydraulic Leak & Pressure Fluctuation"
            recommendation = f"Check hydraulic lines, valves, and pressure seals. Identified issues: {anom_str}."
        elif any("current" in a.lower() or "voltage" in a.lower() for a in anomalies):
            predicted_failure = "Electrical Overload / Power Instability"
            recommendation = f"Check motor winding insulation, supply voltage, and circuit breaker. Identified issues: {anom_str}."
        else:
            predicted_failure = "General Parameter Anomaly"
            recommendation = f"Perform full diagnostic inspection. Identified issues: {anom_str}."
            
    return {
        "health_score": health_score,
        "failure_probability": failure_prob,
        "risk_level": risk_level,
        "predicted_failure": predicted_failure,
        "recommendation": recommendation
    }


def analyze_machine(db: Session, machine_id: int) -> Prediction:
    """
    Fetches the latest sensor reading for a machine, evaluates risk,
    saves a new Prediction, and triggers a Notification if risk is High or Critical.
    """
    machine = db.query(Machine).filter(Machine.id == machine_id).first()
    if not machine:
        raise ValueError(f"Machine with ID {machine_id} not found.")
        
    latest_reading = (
        db.query(SensorReading)
        .filter(SensorReading.machine_id == machine_id)
        .order_by(SensorReading.timestamp.desc())
        .first()
    )
    
    if latest_reading:
        reading_dict = {
            "temperature": latest_reading.temperature,
            "pressure": latest_reading.pressure,
            "vibration": latest_reading.vibration,
            "current": latest_reading.current,
            "rpm": latest_reading.rpm,
            "humidity": latest_reading.humidity,
            "voltage": latest_reading.voltage,
        }
    else:
        # Default baseline if no readings exist
        reading_dict = {}
        
    # pyrefly: ignore [bad-argument-type]
    pred_data = predict_health_and_risk(machine.machine_type, reading_dict)
    
    prediction = Prediction(
        machine_id=machine.id,
        health_score=pred_data["health_score"],
        failure_probability=pred_data["failure_probability"],
        risk_level=pred_data["risk_level"],
        predicted_failure=pred_data["predicted_failure"],
        recommendation=pred_data["recommendation"],
        prediction_time=datetime.utcnow()
    )
    
    db.add(prediction)
    db.commit()
    db.refresh(prediction)
    
    # Auto-generate notification if High or Critical risk
    if pred_data["risk_level"] in ["High", "Critical"]:
        notification = Notification(
            machine_id=machine.id,
            title=f"{pred_data['risk_level']} Risk Alert: {machine.machine_name}",
            message=f"Machine {machine.machine_code} ({machine.machine_name}) is at {pred_data['risk_level']} risk! Health score: {pred_data['health_score']}%. Predicted Issue: {pred_data['predicted_failure']}.",
            priority="Critical" if pred_data["risk_level"] == "Critical" else "Warning",
            is_read=False,
            created_at=datetime.utcnow()
        )
        db.add(notification)
        db.commit()
        
    return prediction
