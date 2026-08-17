"""
===========================================================
Prediction Model
-----------------------------------------------------------
Stores AI-generated predictions for machine health.

Examples:
- Failure Probability
- Health Score
- Risk Level
- Predicted Failure

These predictions are generated from machine
sensor readings using Machine Learning.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

from datetime import datetime

from backend.database import Base


# ==========================================================
# PREDICTION TABLE
# ==========================================================

class Prediction(Base):
    """
    Stores machine failure predictions generated
    by the AI model.
    """

    __tablename__ = "predictions"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Machine for which prediction is generated
    machine_id = Column(
        Integer,
        ForeignKey("machines.id"),
        nullable=False
    )

    # Machine Health Score (0-100)
    health_score = Column(Float)

    # Failure Probability (0-100%)
    failure_probability = Column(Float)

    # Risk Level
    # Low / Medium / High / Critical
    risk_level = Column(String)

    # Example:
    # Bearing Failure
    # Motor Failure
    # Overheating
    predicted_failure = Column(String)

    # AI Recommendation
    recommendation = Column(String)

    # Prediction Time
    prediction_time = Column(
        DateTime,
        default=datetime.utcnow
    )

    machine = relationship(
        "Machine",
        back_populates="predictions"
    )