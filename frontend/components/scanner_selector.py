from router import routes
import streamlit as st

def render_scanner_selector():
    selected_scanner = st.selectbox("Select a scanner", routes.keys(), index=None, placeholder=" Choose your screener")
    return selected_scanner
