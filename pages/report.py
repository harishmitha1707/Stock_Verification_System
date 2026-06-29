import streamlit as st
import pandas as pd
import io

from database.invoice import (
    get_invoice_items
)

from database.scan import (
    get_scan_qty_by_ean
)

# -----------------------------
# VALIDATION
# -----------------------------

if "audit_id" not in st.session_state:

    st.error(
        "No Active Audit"
    )

    st.stop()

audit_id = st.session_state.audit_id

# -----------------------------
# HEADER
# -----------------------------

st.title(
    "Report"
)

# -----------------------------
# LOAD DATA
# -----------------------------

invoice_items = get_invoice_items(
    audit_id
)

report_rows = []

for ean, invoice_qty in invoice_items:

    article = ean[:7]

    size = ean[-3:]

    scanned_qty = get_scan_qty_by_ean(
        audit_id,
        ean
    )

    difference = (
        scanned_qty
        - invoice_qty
    )

    report_rows.append(
        {
            "EAN": ean,
            "Article": article,
            "Size": size,
            "Invoice Qty": invoice_qty,
            "Scanned Qty": scanned_qty,
            "Difference": difference
        }
    )

df = pd.DataFrame(
    report_rows
)

# -----------------------------
# SEARCH
# -----------------------------

search_article = st.text_input(
    "Search Article"
)

if search_article:

    df = df[
        df["Article"]
        .astype(str)
        .str.contains(
            search_article,
            case=False
        )
    ]

# -----------------------------
# FILTER
# -----------------------------

filter_type = st.selectbox(
    "Filter",
    [
        "All",
        "Matched Only",
        "Shortage Only",
        "Excess Only"
    ]
)

if filter_type == "Matched Only":

    df = df[
        df["Difference"] == 0
    ]

elif filter_type == "Shortage Only":

    df = df[
        df["Difference"] < 0
    ]

elif filter_type == "Excess Only":

    df = df[
        df["Difference"] > 0
    ]

# -----------------------------
# TABLE
# -----------------------------

st.dataframe(
    df,
    use_container_width=True,
    hide_index=True
)

# -----------------------------
# SUMMARY
# -----------------------------

st.divider()

col1, col2, col3 = st.columns(3)

with col1:

    st.metric(
        "Total Invoice Qty",
        int(
            df["Invoice Qty"].sum()
        )
    )

with col2:

    st.metric(
        "Total Scanned Qty",
        int(
            df["Scanned Qty"].sum()
        )
    )

with col3:

    st.metric(
        "Total Difference",
        int(
            df["Difference"].sum()
        )
    )
# -----------------------------
# EXCEL DOWNLOAD
# -----------------------------
summary_df = pd.DataFrame(
    {
        "Metric": [
            "Total Invoice Qty",
            "Total Scanned Qty",
            "Total Difference"
        ],
        "Value": [
            int(df["Invoice Qty"].sum()),
            int(df["Scanned Qty"].sum()),
            int(df["Difference"].sum())
        ]
    }
)

shortage_df = df[
    df["Difference"] < 0
]

excess_df = df[
    df["Difference"] > 0
]

st.divider()

output = io.BytesIO()

with pd.ExcelWriter(
    output,
    engine="openpyxl"
) as writer:

    # Sheet 1
    summary_df.to_excel(
        writer,
        sheet_name="Summary",
        index=False
    )

    # Sheet 2
    df.to_excel(
        writer,
        sheet_name="Full Report",
        index=False
    )

    # Sheet 3
    shortage_df.to_excel(
        writer,
        sheet_name="Shortage Only",
        index=False
    )

    # Sheet 4
    excess_df.to_excel(
        writer,
        sheet_name="Excess Only",
        index=False
    )

excel_data = output.getvalue()

st.download_button(
    label="📥 Download Excel Report",
    data=excel_data,
    file_name="stock_verification_report.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    use_container_width=True
)