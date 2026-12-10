import sqlite3
from pathlib import Path
from datetime import datetime

BASE_DIR = Path(__file__).resolve().parents[2]
DATABASE_PATH = BASE_DIR / "payments.db"


def get_connection():
    """Open and return a SQLite database connection."""
    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    """Create the payments table and add is_deleted column if missing."""
    connection = get_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                merchant TEXT NOT NULL,
                amount REAL NOT NULL,
                decision TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        """)

        columns = connection.execute(
            "PRAGMA table_info(payments)"
        ).fetchall()

        column_names = [column["name"] for column in columns]

        if "is_deleted" not in column_names:
            connection.execute(
                """
                ALTER TABLE payments
                ADD COLUMN is_deleted INTEGER NOT NULL DEFAULT 0
                """
            )

        connection.commit()

    finally:
        connection.close()


def get_all_payments():
    """Retrieve all active payment records from SQLite."""
    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM payments WHERE is_deleted = 0"
        )
        return cursor.fetchall()

    finally:
        connection.close()


def create_payment(merchant, amount, decision):
    """Save a payment record in SQLite."""
    connection = get_connection()

    try:
        created_at = datetime.now().isoformat(timespec="seconds")

        cursor = connection.execute(
            """
            INSERT INTO payments (merchant, amount, decision, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (merchant, amount, decision, created_at)
        )

        connection.commit()
        return cursor.lastrowid

    finally:
        connection.close()


def get_payment_by_id(payment_id):
    """Retrieve one active payment using its ID."""
    connection = get_connection()

    try:
        cursor = connection.execute(
            "SELECT * FROM payments WHERE id = ? AND is_deleted = 0",
            (payment_id,)
        )

        return cursor.fetchone()

    finally:
        connection.close()


def delete_payment_by_id(payment_id):
    """Soft-delete a payment instead of permanently removing it."""
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE payments
            SET is_deleted = 1
            WHERE id = ? AND is_deleted = 0
            """,
            (payment_id,)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


def update_payment_by_id(payment_id, merchant, amount):
    """Update an existing payment in SQLite."""
    connection = get_connection()

    try:
        cursor = connection.execute(
            """
            UPDATE payments
            SET merchant = ?, amount = ?
            WHERE id = ?
            """,
            (merchant, amount, payment_id)
        )

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()


if __name__ == "__main__":
    initialize_database()

    updated = update_payment_by_id(
        payment_id=2,
        merchant="Amazon",
        amount=150
    )

    if updated:
        print("Payment updated successfully!")
    else:
        print("Payment not found!")

    payment = get_payment_by_id(2)

    if payment:
        print("Updated payment:")
        print(dict(payment))