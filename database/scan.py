from database.db import get_connection


def add_scan(
    case_id,
    ean,
    is_valid
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO scans
        (
            case_id,
            ean,
            is_valid
        )
        VALUES
        (
            ?,
            ?,
            ?
        )
        """,
        (
            case_id,
            str(ean).strip(),
            int(is_valid)
        )
    )

    conn.commit()

    conn.close()


def get_scans(
    case_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            scan_id,
            ean,
            is_valid
        FROM scans
        WHERE case_id=?
        ORDER BY scan_id
        """,
        (case_id,)
    )

    rows = cur.fetchall()

    conn.close()

    return rows


def delete_scan(
    scan_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM scans
        WHERE scan_id=?
        """,
        (scan_id,)
    )

    conn.commit()

    conn.close()


def delete_all_scans(
    case_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM scans
        WHERE case_id=?
        """,
        (case_id,)
    )

    conn.commit()

    conn.close()


def get_scan_count(
    case_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT COUNT(*)
        FROM scans
        WHERE case_id=?
        """,
        (case_id,)
    )

    count = cur.fetchone()[0]

    conn.close()

    return count
def get_case_scans(case_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            scan_id,
            ean
        FROM scans
        WHERE case_id=?
        ORDER BY scan_id
        """,
        (case_id,)
    )

    data = cur.fetchall()

    conn.close()

    return data
def delete_scan(scan_id):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        DELETE FROM scans
        WHERE scan_id=?
        """,
        (scan_id,)
    )

    conn.commit()

    conn.close()
def get_invalid_count(
    case_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT COUNT(*)
        FROM scans
        WHERE case_id=?
        AND is_valid=0
        """,
        (case_id,)
    )

    count = cur.fetchone()[0]

    conn.close()

    return count
def get_total_scanned_qty(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT COUNT(*)
        FROM scans s
        INNER JOIN cases c
        ON s.case_id = c.case_id
        WHERE c.audit_id=?
        AND s.is_valid=1
        """,
        (audit_id,)
    )

    qty = cur.fetchone()[0]

    conn.close()

    return qty
def get_scan_qty_by_ean(
    audit_id,
    ean
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT COUNT(*)
        FROM scans s
        INNER JOIN cases c
        ON s.case_id = c.case_id
        WHERE c.audit_id=?
        AND s.ean=?
        AND s.is_valid=1
        """,
        (
            audit_id,
            ean
        )
    )

    qty = cur.fetchone()[0]

    conn.close()

    return qty