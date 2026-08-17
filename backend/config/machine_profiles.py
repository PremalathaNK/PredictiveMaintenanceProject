"""
===========================================================
Machine Profiles Configuration
-----------------------------------------------------------
This file stores the normal operating ranges for different
types of machines in the factory.

These values will be used while generating:

- Sensor Readings
- AI Predictions
- Health Score
- Live Sensor Simulation

===========================================================
"""

# ==========================================================
# MACHINE PROFILES
# ==========================================================

MACHINE_PROFILES = {

    "CNC Machine": {
        "temperature": (45, 65),
        "pressure": (80, 120),
        "vibration": (1.0, 3.0),
        "current": (8, 12),
        "rpm": (1800, 3000),
        "humidity": (35, 55),
        "voltage": (400, 430)
    },

    "Hydraulic Press": {
        "temperature": (60, 90),
        "pressure": (180, 250),
        "vibration": (2.0, 5.0),
        "current": (10, 18),
        "rpm": (400, 900),
        "humidity": (40, 60),
        "voltage": (400, 430)
    },

    "Conveyor Belt": {
        "temperature": (30, 50),
        "pressure": (60, 90),
        "vibration": (0.5, 2.5),
        "current": (4, 8),
        "rpm": (500, 1200),
        "humidity": (35, 55),
        "voltage": (400, 430)
    },

    "Robotic Arm": {
        "temperature": (35, 55),
        "pressure": (70, 110),
        "vibration": (1.0, 2.5),
        "current": (6, 12),
        "rpm": (1000, 2200),
        "humidity": (35, 55),
        "voltage": (400, 430)
    },

    "Air Compressor": {
        "temperature": (50, 80),
        "pressure": (150, 220),
        "vibration": (2.0, 4.0),
        "current": (12, 18),
        "rpm": (1200, 1800),
        "humidity": (30, 50),
        "voltage": (400, 430)
    },

    "Packaging Machine": {
        "temperature": (30, 45),
        "pressure": (60, 90),
        "vibration": (1.0, 2.5),
        "current": (4, 8),
        "rpm": (800, 1600),
        "humidity": (35, 55),
        "voltage": (400, 430)
    },

    "Lathe Machine": {
        "temperature": (40, 70),
        "pressure": (80, 120),
        "vibration": (1.5, 3.5),
        "current": (6, 12),
        "rpm": (1000, 2500),
        "humidity": (35, 55),
        "voltage": (400, 430)
    },

    "Drilling Machine": {
        "temperature": (40, 65),
        "pressure": (70, 110),
        "vibration": (1.0, 3.0),
        "current": (5, 10),
        "rpm": (1200, 2800),
        "humidity": (35, 55),
        "voltage": (400, 430)
    },

    "Injection Molding Machine": {
        "temperature": (170, 240),
        "pressure": (150, 220),
        "vibration": (1.5, 4.0),
        "current": (15, 22),
        "rpm": (300, 800),
        "humidity": (30, 50),
        "voltage": (400, 430)
    },

    "Cooling System": {
        "temperature": (15, 30),
        "pressure": (90, 130),
        "vibration": (0.5, 2.0),
        "current": (5, 9),
        "rpm": (800, 1500),
        "humidity": (40, 65),
        "voltage": (400, 430)
    }

}