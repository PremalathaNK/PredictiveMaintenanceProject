"""
===========================================================
Random Data Generator
-----------------------------------------------------------
This file contains helper functions to generate realistic
sensor values based on machine operating ranges.
===========================================================
"""

import random


# ==========================================================
# GENERIC RANGE GENERATOR
# ==========================================================

def generate_value(value_range, anomaly=False, decimal_places=2):
    """
    Generate realistic values.

    If anomaly=True,
    generate a value outside the normal operating range.

    Values will never become negative.
    """

    minimum, maximum = value_range

    if anomaly:

        if random.choice([True, False]):

            value = max(
                0,
                minimum - random.uniform(2, minimum * 0.4)
            )

        else:

            value = maximum + random.uniform(
                maximum * 0.1,
                maximum * 0.3
            )

    else:

        value = random.uniform(minimum, maximum)

    return round(value, decimal_places)


# ==========================================================
# MACHINE HEALTH SCORE
# ==========================================================

def generate_health_score():
    """
    Returns a random machine health score.
    """

    return random.randint(75, 100)


# ==========================================================
# ANOMALY FLAG
# ==========================================================

def generate_anomaly(probability=0.10):
    """
    Returns True approximately 10% of the time.

    Used to simulate abnormal sensor readings.
    """

    return random.random() < probability