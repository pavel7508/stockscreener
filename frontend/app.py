import streamlit as st
from components.header import render_header
from components.scanner_selector import render_scanner_selector


st.set_page_config(layout="wide")

st.title("Stock Analytics")
render_header()




