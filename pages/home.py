import streamlit as st
import pandas as pd


from database.invoice import add_invoice_item
from database.audit import create_audit

st.markdown(
    """
    <div style='text-align:center'>
        <h1>Stock Verification System</h1>
    </div>
    """,
    unsafe_allow_html=True
)

st.divider()

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "➕ Create New Audit",
        use_container_width=True
    ):

        st.session_state.create_mode = True

with col2:

    if st.button(
        "▶ Resume Audit",
        use_container_width=True
    ):

        st.switch_page(
            "pages/resume_audit.py"
        )

# -----------------------------------
# CREATE AUDIT
# -----------------------------------

if st.session_state.get(
    "create_mode",
    False
):

    st.subheader(
        "Create New Audit"
    )

    # -------------------------
    # LOAD INVOICE FILES
    # -------------------------

    uploaded_files = st.file_uploader(
        "Load Invoice Files",
        type=["xlsx"],
        accept_multiple_files=True
    )

    invoice_count = 0
    invoice_qty = 0

    if uploaded_files:

        invoice_count = len(
            uploaded_files
        )

        for file in uploaded_files:

            try:

                df = pd.read_excel(
                    file
                )

                df.columns = [
                    str(col).strip()
                    for col in df.columns
                ]

                invoice_qty += int(
                    pd.to_numeric(
                        df["Qty"],
                        errors="coerce"
                    ).fillna(0).sum()
                )

            except Exception as e:

                st.error(
                    f"Error reading {file.name}"
                )

        st.success(
            f"Loaded Invoices : {invoice_count}"
        )

        st.success(
            f"Total Invoice Qty : {invoice_qty}"
        )

    st.divider()

    audit_date = st.date_input(
        "Audit Date"
    )

    total_cases = st.number_input(
        "Total Cases",
        min_value=1,
        step=1
    )
    if st.button(
        "Start Audit",
        use_container_width=True
    ):

        if invoice_count == 0:

            st.error(
                "Please load invoice files"
            )

            st.stop()

        audit_id = create_audit(
            audit_date.strftime(
                "%d/%m/%Y"
            ),
            int(total_cases),
            invoice_count,
            invoice_qty
        )
        for file in uploaded_files:

            df = pd.read_excel(file)

            df.columns = [
                str(col).strip()
                for col in df.columns
            ]

        for _, row in df.iterrows():

            ean = str(
                row["EAN No"]
            ).strip()[:10]

            qty = int(
                row["Qty"]
            )

            add_invoice_item(
                audit_id,
                ean,
                qty
            )

        st.session_state.audit_id = audit_id
        st.session_state.total_cases = total_cases
        st.session_state.current_case = 1

        st.switch_page(
            "pages/scanner.py"
        )