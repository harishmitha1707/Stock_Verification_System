from database.db import get_connection


def create_case(
    audit_id,
    case_no,
    expected_qty
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO cases
        (
            audit_id,
            case_no,
            expected_qty,
            status
        )
        VALUES
        (
            ?,
            ?,
            ?,
            ?
        )
        """,
        (
            audit_id,
            case_no,
            expected_qty,
            "OPEN"
        )
    )

    conn.commit()

    case_id = cur.lastrowid

    conn.close()

    return case_id


def get_case(
    audit_id,
    case_no
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM cases
        WHERE audit_id=?
        AND case_no=?
        """,
        (
            audit_id,
            case_no
        )
    )

    row = cur.fetchone()

    conn.close()

    return row


def update_case_qty(
    case_id,
    qty
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE cases
        SET expected_qty=?
        WHERE case_id=?
        """,
        (
            qty,
            case_id
        )
    )

    conn.commit()

    conn.close()


def finish_case(
    case_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE cases
        SET status='COMPLETED'
        WHERE case_id=?
        """,
        (case_id,)
    )

    conn.commit()

    conn.close()


def get_completed_cases(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM cases
        WHERE audit_id=?
        AND status='COMPLETED'
        ORDER BY case_no
        """,
        (audit_id,)
    )

    rows = cur.fetchall()

    conn.close()

    return rows
from database.db import get_connection



def update_expected_qty(
    case_id,
    qty
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE cases
        SET expected_qty=?
        WHERE case_id=?
        """,
        (
            qty,
            case_id
        )
    )

    conn.commit()

    conn.close()
def get_completed_cases(audit_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM cases
        WHERE audit_id = ?
        AND status = 'COMPLETED'
        ORDER BY case_no
        """,
        (audit_id,)
    )

    rows = cur.fetchall()

    conn.close()

    return rows

def get_case_by_id(case_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM cases
        WHERE case_id = ?
        """,
        (case_id,)
    )

    row = cur.fetchone()

    conn.close()

    return row

def reopen_case(case_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        UPDATE cases
        SET status = 'OPEN'
        WHERE case_id = ?
        """,
        (case_id,)
    )

    conn.commit()

    conn.close()

def get_all_cases(audit_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM cases
        WHERE audit_id = ?
        ORDER BY case_no
        """,
        (audit_id,)
    )

    rows = cur.fetchall()

    conn.close()

    return rows
def get_started_cases(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT *
        FROM cases
        WHERE audit_id = ?
        AND expected_qty > 0
        ORDER BY case_no
        """,
        (audit_id,)
    )

    rows = cur.fetchall()

    conn.close()

    return rows
def get_next_case_no(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT case_no
        FROM cases
        WHERE audit_id=?
        AND expected_qty > 0
        AND status!='COMPLETED'
        ORDER BY case_no
        LIMIT 1
        """,
        (audit_id,)
    )

    row = cur.fetchone()

    conn.close()

    if row:

        return row[0]

    return None
def get_last_completed_case(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT MAX(case_no)
        FROM cases
        WHERE audit_id=?
        AND status='COMPLETED'
        """,
        (audit_id,)
    )

    row = cur.fetchone()

    conn.close()

    if row[0]:

        return row[0]

    return 0