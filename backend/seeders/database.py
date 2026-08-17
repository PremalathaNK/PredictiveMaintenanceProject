"""
===========================================================
Seeder Database Session
-----------------------------------------------------------
Creates a SQLAlchemy session that will be shared by all
seeders.
===========================================================
"""

from sqlalchemy.orm import sessionmaker

from backend.database import engine

# Create Session Factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)