"""
===========================================================
Database Configuration File
-----------------------------------------------------------
Purpose:
    This file establishes the connection between our
    FastAPI application and the SQLite database.

Why is this file important?
    Every model (Machine, Sensor, Maintenance, etc.)
    will use the objects created here.

Database Used:
    SQLite (Development Phase)

Later:
    We can switch to PostgreSQL by changing only
    the DATABASE_URL variable.
===========================================================
"""

# Import create_engine to create a database connection
from sqlalchemy import create_engine

# sessionmaker is used to create database sessions
from sqlalchemy.orm import sessionmaker

# declarative_base is used to create our model classes
from sqlalchemy.orm import declarative_base


# ==========================================================
# DATABASE URL
# ==========================================================
#
# SQLite database file
#
# This will automatically create:
#
# factoryops.db
#
# inside the project folder if it does not exist.
#
DATABASE_URL = "sqlite:///factoryops.db"


# ==========================================================
# CREATE DATABASE ENGINE
# ==========================================================
#
# Engine is responsible for communicating with the database.
#
# check_same_thread=False
#
# SQLite normally allows only one thread.
#
# FastAPI works with multiple threads,
# therefore this setting is required.
#
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)


# ==========================================================
# SESSION FACTORY
# ==========================================================
#
# Every database operation will happen
# inside a Session.
#
# Example:
#
# session.add(...)
# session.commit()
#
#
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)


# ==========================================================
# BASE CLASS
# ==========================================================
#
# Every table we create
# will inherit from this Base class.
#
# Example:
#
# class Machine(Base):
#
#
Base = declarative_base()


# ==========================================================
# DATABASE SESSION DEPENDENCY
# ==========================================================
#
# This function provides a database session
# whenever an API needs to access the database.
#
# FastAPI will automatically open and close
# the database connection.
#
#
def get_db():
    """
    Creates a new database session.

    Returns
    -------
    Session
        Active SQLAlchemy database session.
    """

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()