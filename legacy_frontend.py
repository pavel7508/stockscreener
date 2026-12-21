import streamlit as st
import pandas as pd
import requests
from yahooreversalscreener import selected_df

#from test import styled_df
#from cvicny import stickers
from financialanalyst import get_balance_sheet, get_format_table



st.set_page_config(layout="wide")

def get_detail():
    st.session_state.data = st.session_state.selected_row

    row = st.session_state.data.selection['rows'][0]
    st.session_state.ticker_name = selected_df.iloc[row]['Ticker']


if not 'data' in st.session_state:
    st.session_state.data = None


if st.session_state.data is None:
    st.dataframe(
                 selected_df,
                 width="content",
                 on_select=get_detail,
                 key="selected_row",
                 hide_index=True,
                 selection_mode="single-row",
                 column_config={selected_df.columns[i]: st.column_config.Column(width="120px") for i in range(1, len(selected_df.columns))}


    )
else:
    st.write(st.session_state.ticker_name)
    balance_sheet_df = get_balance_sheet(st.session_state.ticker_name)
    formatted_balance_sheet = get_format_table(balance_sheet_df)

    zpet = st.button('Zpět')
    st.dataframe(formatted_balance_sheet,
                 column_config={str(formatted_balance_sheet.columns[i]): st.column_config.Column(width="smallx") for i in range(1, len(formatted_balance_sheet.columns))}
                 )
    if zpet:
        st.session_state.data = None
        st.rerun()

