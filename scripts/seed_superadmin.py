"""
Crea únicamente el usuario SUPER_ADMIN (BD vacía).
Idempotente: si ya existe, no lo duplica.
Credenciales por env vars (recomendado en prod):
  SUPERADMIN_ID, SUPERADMIN_EMAIL, SUPERADMIN_PASSWORD, SUPERADMIN_FIRST_NAME, SUPERADMIN_LAST_NAME
Si no se define SUPERADMIN_PASSWORD, se usa 'super123' SOLO para desarrollo local.
"""
import os
import sys

# Permite ejecutar como: python scripts/seed_superadmin.py
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app, db
from app.models.user import User


def seed_superadmin():
    app = create_app()
    with app.app_context():
        identification = os.getenv("SUPERADMIN_ID", "0000000001")
        email = os.getenv("SUPERADMIN_EMAIL", "super@admin.com")
        password = os.getenv("SUPERADMIN_PASSWORD", "super123")
        first_name = os.getenv("SUPERADMIN_FIRST_NAME", "Super")
        last_name = os.getenv("SUPERADMIN_LAST_NAME", "Admin")

        existing = User.query.filter(
            (User.identification_number == identification) | (User.email == email)
        ).first()
        if existing:
            print(f"SUPER_ADMIN ya existe (id={existing.id}, identification={existing.identification_number}). No se crea otro.")
            return

        sa = User(
            identification_number=identification,
            email=email,
            first_name=first_name,
            last_name=last_name,
            role="SUPER_ADMIN",
            club_id=None,
            is_active=True,
        )
        sa.set_password(password)
        db.session.add(sa)
        db.session.commit()
        print(f"SUPER_ADMIN creado (identification={identification}).")


if __name__ == "__main__":
    seed_superadmin()
