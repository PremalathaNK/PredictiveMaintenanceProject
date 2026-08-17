"""
===========================================================
Inventory Seeder
-----------------------------------------------------------
Populates spare parts inventory data for maintenance operations.
===========================================================
"""

from backend.models.inventory import Inventory


SPARE_PARTS = [
    {"part_name": "High-Speed CNC Bearing", "category": "Bearings", "supplier": "SKF Bearings", "quantity": 18, "minimum_stock": 5, "unit_cost": 4500.0, "unit": "Pcs", "status": "Available"},
    {"part_name": "Hydraulic Cylinder Seal Kit", "category": "Seals", "supplier": "Bosch Rexroth", "quantity": 3, "minimum_stock": 8, "unit_cost": 2800.0, "unit": "Kit", "status": "Low Stock"},
    {"part_name": "Industrial Synthetic Gear Oil (ISO 220)", "category": "Lubricants", "supplier": "Shell Lubricants", "quantity": 120, "minimum_stock": 30, "unit_cost": 850.0, "unit": "Liters", "status": "Available"},
    {"part_name": "Heavy-Duty Conveyor Belt Drive Motor (5kW)", "category": "Motors", "supplier": "Siemens", "quantity": 2, "minimum_stock": 2, "unit_cost": 35000.0, "unit": "Pcs", "status": "Available"},
    {"part_name": "Precision Vibration Sensor Module", "category": "Sensors", "supplier": "IFM Electronic", "quantity": 4, "minimum_stock": 10, "unit_cost": 6200.0, "unit": "Pcs", "status": "Low Stock"},
    {"part_name": "High-Pressure Hydraulic Hose (2m)", "category": "Hoses", "supplier": "Parker Hannifin", "quantity": 25, "minimum_stock": 5, "unit_cost": 1400.0, "unit": "Pcs", "status": "Available"},
    {"part_name": "Pneumatic Air Filter & Regulator Unit", "category": "Filters", "supplier": "Festo", "quantity": 12, "minimum_stock": 4, "unit_cost": 3200.0, "unit": "Pcs", "status": "Available"},
    {"part_name": "CNC Spindle Cooling Fluid", "category": "Coolants", "supplier": "Castrol", "quantity": 60, "minimum_stock": 20, "unit_cost": 450.0, "unit": "Liters", "status": "Available"},
    {"part_name": "Robotic Joint Servomotor Actuator", "category": "Motors", "supplier": "Fanuc", "quantity": 1, "minimum_stock": 3, "unit_cost": 85000.0, "unit": "Pcs", "status": "Low Stock"},
    {"part_name": "Heavy-Duty V-Belt (A-55)", "category": "Belts", "supplier": "Gates Belts", "quantity": 45, "minimum_stock": 15, "unit_cost": 650.0, "unit": "Pcs", "status": "Available"},
    {"part_name": "Thermal Infrared Temperature Sensor", "category": "Sensors", "supplier": "Fluke Systems", "quantity": 6, "minimum_stock": 4, "unit_cost": 7800.0, "unit": "Pcs", "status": "Available"},
    {"part_name": "Air Compressor Inlet Cartridge Filter", "category": "Filters", "supplier": "Atlas Copco", "quantity": 8, "minimum_stock": 5, "unit_cost": 2100.0, "unit": "Pcs", "status": "Available"},
]


def seed_inventory(db):
    """
    Inserts spare parts inventory data idempotently.
    """
    inserted_count = 0

    for part_data in SPARE_PARTS:
        existing = db.query(Inventory).filter(Inventory.part_name == part_data["part_name"]).first()
        if not existing:
            part = Inventory(**part_data)
            db.add(part)
            inserted_count += 1

    db.commit()
    print(f"✅ Inventory checked/inserted : {inserted_count} new spare parts.")
