from frontend.components.scanner_selector import render_scanner_selector
from router import routes
from StockDatabase import StockDatabase
from configbackend import DB_PATH
import streamlit as st

database = StockDatabase(DB_PATH)
database.connect()

selected_scanner = render_scanner_selector()
if selected_scanner:
    result = routes[selected_scanner](database)
    st.dataframe(result)
print(selected_scanner, flush=True)

database.close()
