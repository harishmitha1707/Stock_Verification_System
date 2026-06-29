import streamlit as st

from database.case import (
    get_started_cases
)
from database.scan import (
    get_scan_count
)

st.title(
    "Completed Cases"
)

if "audit_id" not in st.session_state:

    st.error(
        "No Active Audit"
    )

    st.stop()

audit_id = st.session_state.audit_id

cases = get_started_cases(
    audit_id
)

if not cases:

    st.info(
        "No Completed Cases"
    )

else:

    for row in cases:

        case_id = row[0]

        case_no = row[2]

        col1, col2 = st.columns(
            [4,1]
        )

        scan_count = get_scan_count(
            case_id
        )

        with col1:

            st.write(
                f"Case {case_no} | Qty : {scan_count}"
            )

        with col2:

            if st.button(
                "View Case",
                key=f"view_{case_id}"
            ):

                st.session_state.view_case_id = case_id

                st.switch_page(
                    "pages/case_detail.py"
                )

st.divider()

total_cases = st.session_state.total_cases

current_case = st.session_state.current_case

if current_case < total_cases:

    if st.button(
        "➕ Add Next Case",
        use_container_width=True
    ):

        st.session_state.current_case += 1

        st.switch_page(
            "pages/scanner.py"
        )

else:

    if st.button(
        "📊 Generate Report",
        use_container_width=True
    ):

        st.switch_page(
            "pages/report.py"
        )
