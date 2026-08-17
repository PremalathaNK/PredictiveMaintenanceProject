"""
===========================================================
Notifications Seeder
-----------------------------------------------------------
Populates initial system notifications and alerts.
===========================================================
"""

from datetime import datetime, timedelta
from backend.models.machine import Machine
from backend.models.notification import Notification


def seed_notifications(db):
    """
    Generates initial notifications for machines idempotently.
    """
    if db.query(Notification).count() > 0:
        print("✅ Notifications checked: records already exist.")
        return

    machines = db.query(Machine).limit(5).all()
    if not machines:
        return

    sample_alerts = [
        ("High Temperature Warning", "Machine detected operating 15°C above baseline threshold. Inspect cooling system.", "Warning"),
        ("Preventive Maintenance Due", "Scheduled 90-day preventive maintenance service is due in 3 days.", "Info"),
        ("Abnormal Vibration Level", "Vibration sensor detected severe unbalance (4.2 mm/s). Immediate inspection recommended.", "Critical"),
        ("Low Lubricant Pressure", "Oil pressure dropped below safe minimum threshold (70 PSI).", "Warning"),
        ("System Diagnostic Complete", "Weekly automated AI health analysis completed across all production lines.", "Info")
    ]

    inserted_count = 0
    for idx, machine in enumerate(machines):
        title, msg, priority = sample_alerts[idx % len(sample_alerts)]
        notif = Notification(
            machine_id=machine.id,
            title=title,
            message=msg,
            priority=priority,
            is_read=False,
            created_at=datetime.utcnow() - timedelta(hours=idx * 4)
        )
        db.add(notif)
        inserted_count += 1

    db.commit()
    print(f"✅ Notifications inserted : {inserted_count} new notifications.")
