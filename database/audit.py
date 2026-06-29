from database.db import get_connection


def create_audit(
    audit_date,
    total_cases,
    invoice_count,
    invoice_qty
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO audits
        (
            created_date,
            total_cases,
            invoice_count,
            invoice_qty,
            status
        )
        VALUES
        (
            ?,
            ?,
            ?,
            ?,
            ?
        )
        """,
        (
            audit_date,
            total_cases,
            invoice_count,
            invoice_qty,
            "OPEN"
        )
    )

    conn.commit()

    audit_id = cur.lastrowid

    conn.close()

    return audit_id

def get_audit(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM audits
        WHERE audit_id=?
        """,
        (audit_id,)
    )

    row = cur.fetchone()

    conn.close()

    return row


def get_open_audits():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM audits
        WHERE status='OPEN'
        ORDER BY audit_id DESC
        """
    )

    rows = cur.fetchall()

    conn.close()

    return rows
def get_audit(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM audits
        WHERE audit_id=?
        """,
        (audit_id,)
    )

    row = cur.fetchone()

    conn.close()

    return row
def get_open_audits():

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            audit_id,
            created_date,
            total_cases,
            invoice_count,
            invoice_qty
        FROM audits
        WHERE status='OPEN'
        ORDER BY audit_id DESC
        """
    )

    rows = cur.fetchall()

    conn.close()

    return rows