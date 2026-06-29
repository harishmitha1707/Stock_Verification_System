import sqlite3


DB_NAME = "stock_verification.db"


def get_connection():

    conn = sqlite3.connect(
        DB_NAME,
        check_same_thread=False
    )

    return conn


def create_tables():

    conn = get_connection()

    cur = conn.cursor()

    # AUDITS
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS invoice_items(
            invoice_item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            audit_id INTEGER,
            ean TEXT,
            invoice_qty INTEGER
        )
        """
    )

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS audits(
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_date TEXT,
            total_cases INTEGER,
            invoice_count INTEGER,
            invoice_qty INTEGER,
            status TEXT
        )
        """
    )

    # CASES

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS cases(
            case_id INTEGER PRIMARY KEY AUTOINCREMENT,
            audit_id INTEGER,
            case_no INTEGER,
            expected_qty INTEGER,
            status TEXT
        )
        """
    )

    # SCANS

    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS scans(
            scan_id INTEGER PRIMARY KEY AUTOINCREMENT,
            case_id INTEGER,
            ean TEXT,
            is_valid INTEGER
        )
        """
    )

    conn.commit()

    conn.close()

def init_db():

    create_tables()