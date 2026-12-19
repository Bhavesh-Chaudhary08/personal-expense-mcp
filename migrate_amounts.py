
import sqlite3
from decimal import Decimal

DB_PATH = "expenses.db"

connection = sqlite3.connect(DB_PATH)

try:
    cursor = connection.cursor()

    # Convert existing paise values into rupees
    cursor.execute("""
        UPDATE expenses
        SET amount = CAST(amount AS REAL) / 100
    """)

    cursor.execute("""
        UPDATE income
        SET amount = CAST(amount AS REAL) / 100
    """)

    connection.commit()

    print("Database migration completed!")

    for table in ("expenses", "income"):
        cursor.execute(f"SELECT id, amount FROM {table}")
        print(f"\n{table.upper()} records:")

        for record in cursor.fetchall():
            print(record)

except Exception:
    connection.rollback()
    raise

finally:
    connection.close()
