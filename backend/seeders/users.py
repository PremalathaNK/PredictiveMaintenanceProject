"""
===========================================================
User Seeder
-----------------------------------------------------------
Inserts sample users into the database.
===========================================================
"""

# ==========================================================
# IMPORTS
# ==========================================================

from backend.models.user import User


# ==========================================================
# FUNCTION
# ==========================================================

def seed_users(db):
    """
    Inserts sample users idempotently.
    """

    users = [

        User(
            name="Factory Admin",
            email="admin@factoryops.com",
            password="admin123",
            role="Admin"
        ),

        User(
            name="Rahul Sharma",
            email="rahul@factoryops.com",
            password="password",
            role="Maintenance Engineer"
        ),

        User(
            name="Anita Singh",
            email="anita@factoryops.com",
            password="password",
            role="Maintenance Engineer"
        ),

        User(
            name="Vikram Patel",
            email="vikram@factoryops.com",
            password="password",
            role="Machine Operator"
        ),

        User(
            name="Priya Nair",
            email="priya@factoryops.com",
            password="password",
            role="Production Manager"
        )

    ]

    inserted_count = 0
    for user in users:
        existing = db.query(User).filter(User.email == user.email).first()
        if not existing:
            db.add(user)
            inserted_count += 1

    db.commit()

    print(f"✅ Users checked/inserted: {inserted_count} new users.")