from getpass import getpass

from app.database import SessionLocal
from app.models import Employee, User, Role
from app.security import hash_password


def main():
    db = SessionLocal()

    try:
        email = input("Employee email: ").strip().lower()
        password = getpass("Password: ")
        confirm_password = getpass("Confirm password: ")

        if password != confirm_password:
            print("Passwords do not match.")
            return

        employee = db.query(Employee).filter(
            Employee.email == email
        ).first()

        if not employee:
            print("No employee found with that email.")
            return

        existing_user = db.query(User).filter(
            User.email == email
        ).first()

        if existing_user:
            print("User account already exists.")
            return

        role_name = input("Role (EMPLOYEE/HR/ADMIN): ").strip().upper()

        role = db.query(Role).filter(
            Role.role_name == role_name
        ).first()

        if not role:
            print("Invalid role.")
            return

        user = User(
            employee_id=employee.id,
            email=email,
            password_hash=hash_password(password),
            role_id=role.id
        )

        db.add(user)
        db.commit()

        print(f"User created successfully: {email} ({role_name})")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    main()
