import streamlit as st

from database.db import init_db

init_db()

st.set_page_config(
    page_title="Stock Verification System",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.switch_page(
    "pages/home.py"
)