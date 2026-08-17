"""
Import all database models.

This allows SQLAlchemy to discover every model
when the package is imported.
"""

from .machine import Machine
from .user import User
from .sensor import SensorReading
from .maintenance import Maintenance
from .incident import Incident
from .prediction import Prediction
from .inventory import Inventory
from .notification import Notification