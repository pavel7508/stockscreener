import streamlit as st

def render_header():
    page = st.navigation([
        st.Page("views/home.py", title="Home"),
        st.Page("views/screener.py", title="Screener"),
        st.Page("views/detail.py", title="Stock Detail")
    ])
    page.run()