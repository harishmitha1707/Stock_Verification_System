import streamlit as st

def hide_sidebar():

    st.markdown("""
    <style>

    section[data-testid="stSidebar"] {
        display:none !important;
    }

    [data-testid="stSidebarNav"] {
        display:none !important;
    }

    button[kind="header"] {
        display:none !important;
    }

    #MainMenu {
        visibility:hidden;
    }

    footer {
        visibility:hidden;
    }

    header {
        visibility:hidden;
    }

    </style>
    """, unsafe_allow_html=True)