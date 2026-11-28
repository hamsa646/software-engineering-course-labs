
"""Car rental management system with improved security."""

import hashlib
import os
import re
import secrets
import sqlite3
import tempfile
from datetime import datetime

# Global rental state
fleet = {}
bookings = []
conn = sqlite3.connect(":memory:")
conn.execute(
    "CREATE TABLE customers (name TEXT, licence TEXT, phone TEXT)"
)


def add_car(plate, model="Unknown", daily_rate=0, features=None):
    """Add a car to the rental fleet."""
    if not plate:
        raise ValueError("Car plate cannot be empty")

    if daily_rate < 0:
        raise ValueError("Daily rate cannot be negative")

    if features is None:
        features = []

    fleet[plate] = {
        "model": model,
        "rate": daily_rate,
        "available": True,
        "features": features
    }
    return fleet[plate]


def register_customer(name, licence, phone):
    """Register a customer using a parameterized SQL query."""
    conn.execute(
        "INSERT INTO customers VALUES (?, ?, ?)",
        (name, licence, phone)
    )


def find_customer(name):
    """Find a customer safely using a parameterized query."""
    query = "SELECT * FROM customers WHERE name = ?"
    return conn.execute(query, (name,)).fetchall()


def rent_car(plate, customer, start, end):
    """Rent an available car to a registered customer."""
    if not find_customer(customer):
        raise ValueError("Customer not registered")

    if plate not in fleet:
        raise ValueError("Car not found")

    if not fleet[plate]["available"]:
        raise ValueError("Car is not available")

    days = (
        datetime.strptime(end, "%Y-%m-%d")
        - datetime.strptime(start, "%Y-%m-%d")
    ).days

    if days <= 0:
        raise ValueError("End date must be after start date")

    cost = days * fleet[plate]["rate"]
    fleet[plate]["available"] = False

    bookings.append({
        "code": booking_code(),
        "plate": plate,
        "customer": customer,
        "days": days,
        "cost": cost
    })
    return cost


def return_car(plate, km_driven):
    """Return a rented car and calculate any extra distance charge."""
    if plate not in fleet:
        return None

    fleet[plate]["available"] = True

    if km_driven > 300:
        return (km_driven - 300) * 5

    return 0


def booking_code():
    """Generate a secure random booking code."""
    return f"BK-{secrets.randbelow(90000) + 10000}"


def licence_hash(licence):
    """Generate a SHA-256 hash of a driving licence."""
    return hashlib.sha256(licence.encode()).hexdigest()


def apply_promo(rule, amount):
    """Apply an approved promotional rule."""
    promo_rules = {
        "amount = amount * 0.9": 0.9
    }

    if rule not in promo_rules:
        raise ValueError("Invalid promotional rule")

    return amount * promo_rules[rule]


def is_valid_plate(plate):
    """Check whether a vehicle registration plate is valid."""
    return bool(
        re.fullmatch(r"[A-Z]{2}[0-9]{2}[A-Z]{1,2}[0-9]{4}", plate)
    )


def write_receipt(booking):
    """Write a booking receipt to a securely created temporary file."""
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        suffix=".txt",
        delete=False
    ) as receipt:
        receipt.write(
            f"Booking {booking['code']}: {booking['plate']} "
            f"for {booking['days']} days = Rs.{booking['cost']}\n"
        )
        return receipt.name


def admin_login(user, password):
    """Verify administrator credentials using an environment variable."""
    admin_password = os.environ.get("CAR_RENTAL_ADMIN_PASSWORD")

    if not admin_password:
        return False

    return user == "admin" and secrets.compare_digest(
        password, admin_password
    )


def available_cars():
    """Return the registration plates of all available cars."""
    return [
        plate
        for plate, details in fleet.items()
        if details["available"]
    ]


def main():
    """Run the car rental demonstration."""
    add_car("KA01AB1234", "Swift", 1500)
    add_car("KA02CD5678", "Innova", 3000)
    add_car("KA03EF9999", "Nexon", 500)

    register_customer("Ravi", "DL-0420110012345", "9845012345")
    register_customer("Meera", "DL-0420110099999", "9845099999")

    print(
        "Rent Swift:",
        rent_car("KA01AB1234", "Ravi", "2026-11-01", "2026-11-04")
    )
    print(
        "Rent Innova:",
        rent_car("KA02CD5678", "Ravi", "2026-11-10", "2026-11-12")
    )
    print("Lookup injection:", find_customer("x' OR '1'='1"))
    print("Extra km charge:", return_car("KA01AB1234", 420))
    print("Return unknown car:", return_car("XX00XX0000", 50))
    print("Promo price:", apply_promo("amount = amount * 0.9", 4500))
    print("Plate valid?", is_valid_plate("KA01AB1234"))
    print("Licence hash:", licence_hash("DL-0420110012345"))
    print("Admin:", admin_login("admin", ""))
    print("Available:", available_cars())

    print("Receipt saved to:", write_receipt(bookings[0]))


if __name__ == "__main__":
    main()
