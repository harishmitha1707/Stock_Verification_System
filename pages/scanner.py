import streamlit as st


from database.case import (
    get_case,
    create_case,
    update_case_qty,
    finish_case
)

from database.scan import (
    add_scan,
    get_scans,
    delete_scan,
    delete_all_scans,
    get_scan_count,
    get_invalid_count
)

# -----------------------------
# VALIDATION
# -----------------------------

if "audit_id" not in st.session_state:

    st.error("No Active Audit")

    st.stop()

if "current_case" not in st.session_state:

    st.session_state.current_case = 1

# -----------------------------
# LOAD CASE
# -----------------------------

audit_id = st.session_state.audit_id

case_no = st.session_state.current_case

case_data = get_case(
    audit_id,
    case_no
)

if case_data is None:

    create_case(
        audit_id,
        case_no,
        0
    )

    case_data = get_case(
        audit_id,
        case_no
    )

case_id = case_data[0]

expected_qty = int(case_data[3])

# -----------------------------
# HEADER
# -----------------------------

# -----------------------------
# HEADER
# -----------------------------

total_cases = int(
    st.session_state.total_cases
)

st.markdown(
    f"""
    <h2>
    Current Case : {case_no} / {total_cases}
    </h2>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# PRODUCT COUNT
# -----------------------------

product_count = st.number_input(
    "Product Count",
    min_value=0,
    value=expected_qty,
    key=f"qty_{case_id}"
)

if product_count != expected_qty:

    update_case_qty(
        case_id,
        product_count
    )

    st.rerun()

# -----------------------------
# PROGRESS
# -----------------------------

scan_count = get_scan_count(
    case_id
)

st.markdown(
    f"## Progress : {scan_count} / {product_count}"
)
if scan_count > product_count:

    st.error(
        f"Extra Scan Found : "
        f"{scan_count - product_count}"
    )

st.divider()

# -----------------------------
# SCAN BOX
# -----------------------------

if "scan_reset" not in st.session_state:
    st.session_state.scan_reset = 0

scan_text = st.text_area(
    "Scan Products",
    key=f"scan_box_{case_id}_{st.session_state.scan_reset}",
    height=250
)

# -----------------------------
# SAVE SCANS
# -----------------------------

if st.button(
    "Save Scans",
    key=f"save_{case_id}"
):

    scans = scan_text.splitlines()

    invalid_codes = []

    for code in scans:

        code = code.strip()
        if len(code) > 10:

            code = code[:10]

        if not code:
            continue

        VALID_SIZES = [
            "010",
            "020",
            "030",
            "040",
            "050",
            "060",
            "070",
            "080",
            "090",
            "100",
            "110",
            "120",
            "130"
        ]

        is_valid = True

        if not code.isdigit():

            is_valid = False

        elif len(code) != 10:

            is_valid = False

        else:

            size_code = code[-3:]

            if size_code not in VALID_SIZES:

                is_valid = False

        add_scan(
            case_id,
            code,
            is_valid
        )
    if invalid_codes:

        st.error(
        "Invalid EAN(s): "
        + ", ".join(invalid_codes)
    )
        # Clear textbox
    st.session_state.scan_reset += 1

    st.rerun()

# -----------------------------
# SCAN LIST
# -----------------------------

st.divider()

scans = get_scans(
    case_id
)

if scans:

    for scan_id, ean, is_valid in scans:

        c1, c2 = st.columns(
            [12, 1]
        )

        with c1:

            if is_valid:

                st.write(ean)

            else:

                st.markdown(
                f"""
                <span style='color:red'>
                {ean}
                (Invalid EAN)
                </span>
                """,
                unsafe_allow_html=True
            )

        with c2:

            if st.button(
                "❌",
                key=f"del_{scan_id}"
            ):

                delete_scan(
                    scan_id
                )

                st.rerun()

# -----------------------------
# BUTTONS
# -----------------------------

st.divider()

col1, col2 = st.columns(2)

# RESET CASE

with col1:

    if st.button(
        "Reset Case",
        use_container_width=True
    ):

        delete_all_scans(
            case_id
        )

        st.rerun()

# FINISH CASE

with col2:

    invalid_count = get_invalid_count(case_id)

    finish_enabled = (
        product_count > 0
        and
        scan_count == product_count
        and
        invalid_count == 0
    )


    if st.button(
        "Finish Case",
        disabled=not finish_enabled,
        use_container_width=True
    ):

        finish_case(
            case_id
        )

        st.switch_page(
            "pages/completed_cases.py"
        )
st.divider()