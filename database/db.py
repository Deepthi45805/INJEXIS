
import sqlite3
from datetime import datetime, timezone


DATABASE_NAME = "injexis.db"


def get_connection():
    return sqlite3.connect(DATABASE_NAME)


def initialize_database():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS invoice_scans (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            vendor_name TEXT,
            risk_score INTEGER,
            risk_level TEXT,
            vendor_status TEXT,
            scan_date TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_invoice_scan(
    filename,
    vendor_name,
    risk_score,
    risk_level,
    vendor_status
):

    connection = get_connection()

    cursor = connection.cursor()

    scan_date = datetime.now(
        timezone.utc
    ).isoformat()

    cursor.execute("""
        INSERT INTO invoice_scans (
            filename,
            vendor_name,
            risk_score,
            risk_level,
            vendor_status,
            scan_date
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        filename,
        vendor_name,
        risk_score,
        risk_level,
        vendor_status,
        scan_date
    ))

    connection.commit()
    connection.close()


def get_scan_history():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM invoice_scans
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records
