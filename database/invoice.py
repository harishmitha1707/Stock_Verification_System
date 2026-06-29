from database.db import get_connection


def add_invoice_item(
    audit_id,
    ean,
    qty
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO invoice_items
        (
            audit_id,
            ean,
            invoice_qty
        )
        VALUES
        (
            ?,
            ?,
            ?
        )
        """,
        (
            audit_id,
            str(ean).strip()[:10],
            int(qty)
        )
    )

    conn.commit()

    conn.close()
def get_invoice_items(
    audit_id
):

    conn = get_connection()

    cur = conn.cursor()

    cur.execute(
        """
        SELECT
            ean,
            invoice_qty
        FROM invoice_items
        WHERE audit_id=?
        ORDER BY ean
        """,
        (audit_id,)
    )

    rows = cur.fetchall()

    conn.close()

    return rows