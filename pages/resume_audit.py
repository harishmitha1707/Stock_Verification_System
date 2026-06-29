import streamlit as st

from database.audit import (
    get_open_audits
)

from database.case import (
    get_last_completed_case
)

st.title(
    "Resume Audit"
)

audits = get_open_audits()

if not audits:

    st.info(
        "No Open Audits Found"
    )

    st.stop()

for audit in audits:

    audit_id = audit[0]

    audit_date = audit[1]

    total_cases = audit[2]

    invoice_count = audit[3]

    invoice_qty = audit[4]

    st.container()

    col1, col2 = st.columns(
        [5, 1]
    )

    with col1:

        st.markdown(
            f"""
            **Audit #{audit_id}**

            Date : {audit_date}

            Invoice Count : {invoice_count}

            Invoice Qty : {invoice_qty}

            Total Cases : {total_cases}
            """
        )

    with col2:
        st.write(
            "Audit ID:",
            audit_id
        )

        st.write(
            "Last Completed:",
            get_last_completed_case(
            audit_id
            )
        )
        if st.button(
            "Resume",
            key=f"resume_{audit_id}"
        ):

            last_completed = get_last_completed_case(
                audit_id
            )

            next_case = last_completed + 1

            if next_case is None:

                next_case = (
                    total_cases
                )

            st.session_state.audit_id = (
                audit_id
            )

            st.session_state.total_cases = (
                total_cases
            )

            st.session_state.current_case = (
                next_case
            )

            st.switch_page(
                "pages/scanner.py"
            )

    st.divider()