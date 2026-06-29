import streamlit as st

from database.case import (
    get_case_by_id,
    update_case_qty,
    reopen_case
)

from database.scan import (
    get_scans,
    add_scan,
    delete_scan,
    delete_all_scans,
    get_scan_count
)

if "view_case_id" not in st.session_state:

    st.error(
        "No Case Selected"
    )

    st.stop()

case_id = st.session_state.view_case_id

case_data = get_case_by_id(
    case_id
)

case_no = case_data[2]

expected_qty = int(
    case_data[3]
)

st.title(
    f"Case {case_no}"
)

# -----------------
# PRODUCT COUNT
# -----------------

product_count = st.number_input(
    "Product Count",
    min_value=0,
    value=expected_qty
)

if product_count != expected_qty:

    update_case_qty(
        case_id,
        product_count
    )

    reopen_case(
        case_id
    )

    st.rerun()

# -----------------
# PROGRESS
# -----------------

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

# -----------------
# ADD NEW SCANS
# -----------------

if "detail_scan_reset" not in st.session_state:

    st.session_state.detail_scan_reset = 0

scan_text = st.text_area(
    "Add New Scans",
    key=f"detail_scan_{st.session_state.detail_scan_reset}",
    height=250
)

if st.button(
    "Save Scans"
):

    scans = scan_text.splitlines()

    for code in scans:

        code = code.strip()

        if code:

            is_valid = True

            if not code.isdigit():
                is_valid = False

            elif len(code) < 10:
                is_valid = False

            else:

                size = code[:10][-3:]

                valid_sizes = [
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

                if size not in valid_sizes:
                    is_valid = False

            add_scan(
                case_id,
                code,
                is_valid
            )

    reopen_case(
        case_id
    )

    st.session_state.detail_scan_reset += 1

    st.rerun()

# -----------------
# EXISTING SCANS
# -----------------

st.divider()

scans = get_scans(
    case_id
)

for scan_id, ean, is_valid in scans:

    c1, c2 = st.columns(
        [12,1]
    )

    with c1:

        if is_valid:

            st.write(ean)

        else:

            st.markdown(
                f"<span style='color:red'>{ean} (Invalid EAN)</span>",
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

            reopen_case(
                case_id
            )

            st.rerun()

# -----------------
# BUTTONS
# -----------------

st.divider()

col1, col2, col3 = st.columns(3)

with col1:

    if st.button(
        "Reset Case",
        use_container_width=True
    ):

        delete_all_scans(
            case_id
        )

        reopen_case(
            case_id
        )

        st.rerun()

with col2:

    if st.button(
        "Save Changes",
        use_container_width=True
    ):

        st.success(
            "Changes Saved"
        )

with col3:

    if st.button(
        "Back",
        use_container_width=True
    ):

        st.switch_page(
            "pages/completed_cases.py"
        )