import streamlit as st
import pandas as pd
import requests
#from yahooreversalscreener import selected_df
#from test import styled_df
from cvicny import stickers
from financialanalyst import get_balance_sheet, get_format_table
from configfrontend import column_config_detail
#from configfrontend import main_config

st.set_page_config(layout="wide")

def get_detail():
    st.session_state.data = st.session_state.selected_row

    row = st.session_state.data.selection['rows'][0]
    st.session_state.ticker_name = stickers.iloc[row]['Ticker']


if not 'data' in st.session_state:
    st.session_state.data = None


if st.session_state.data is None:
    st.dataframe(
                 stickers,
                 width="content",
                 on_select=get_detail,
                 key="selected_row",
                 hide_index=True,
                 selection_mode="single-row",
                 column_config={stickers.columns[i]: st.column_config.Column(width="120px") for i in range(1, len(stickers.columns))}


    )
else:
    st.write(st.session_state.ticker_name)
    balance_sheet_df = get_balance_sheet(st.session_state.ticker_name)
    formatted_balance_sheet = get_format_table(balance_sheet_df)
    st.write(formatted_balance_sheet.columns.tolist())
    zpet = st.button('Zpět')
    st.dataframe(formatted_balance_sheet,
                 column_config={str(formatted_balance_sheet.columns[i]): st.column_config.Column(width="smallx") for i in range(1, len(formatted_balance_sheet.columns))}
                 )
    if zpet:
        st.session_state.data = None
        st.rerun()

