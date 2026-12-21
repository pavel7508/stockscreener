import pandas as pd
import yfinance as yf
from configfrontend import index_income_stmt, index_margin, signal




# revenue qurter over quarter growth
def growth(ticker, previous=1):
    tickerg = yf.Ticker(ticker)
    finance = tickerg.quarterly_income_stmt

    print(finance.index)
    if "Operating Revenue" in finance.index:
        revenue_diff_percent = round(((finance.loc['Operating Revenue'][0]-finance.loc['Operating Revenue'][previous])/finance.loc['Operating Revenue'][previous]*100), 2)
        return revenue_diff_percent
    return None

def get_signal(revenue_growth):
    if revenue_growth is None:
        s = signal[3]

    elif revenue_growth > 3:
        s = signal[0]
    elif revenue_growth < -3:
        s = signal[1]
    elif revenue_growth <= 3 and revenue_growth >= -3:
        s = signal[2]
    else:
        s = signal[3]

    return s

def get_margin(sliced_ticker):
    gross_margin = round(sliced_ticker.reindex('Gross Profit')/sliced_ticker.reindex('Operating Revenue')*100, 2)
    operating_margin = round(sliced_ticker.reindex('Operating Income')/sliced_ticker.reindex('Operating Revenue')*100, 2)
    net_margin = round(sliced_ticker.reindex('Net Income')/sliced_ticker.reindex('Operating Revenue')*100, 2)
    sliced_ticker.loc['Gross Margin'] = gross_margin
    sliced_ticker.loc["Operating Margin"] = operating_margin
    sliced_ticker.loc['Net Margin'] = net_margin
    nove_poradi=[0, 1, 7, 2, 8, 3, 4, 5, 9, 6]
    sliced_ticker = sliced_ticker.reindex(nove_poradi)
    return sliced_ticker

def get_balance_sheet(ticker):
    tickerbs = yf.Ticker(ticker)
    ticker_balance_sheet = tickerbs.quarterly_income_stmt
    sliced_ticker = ticker_balance_sheet.loc[index_income_stmt].iloc[:, 0:4]
    sliced_ticker.columns = sliced_ticker.columns.date

    ticker_with_margins = get_margin(sliced_ticker)

    return ticker_with_margins

def get_format_table(ticker):

    def get_short_value(x):
        if abs(x) > 1000000000:
            return f"{x / 1000000000:.2f} B"
        elif abs(x) > 1000000:
            return f"{x / 1000000:.2f} M"
        elif abs(x) > 1000:
            return f"{x / 1000:.2f} K"
        else:
            return f"{x:.2f}"

    def f(row):
        if row.name in index_margin:
            return row.map(lambda x: f"{x:.2f} %")
        else:
            return row.map(get_short_value)

    formatted_table = ticker.apply(f, axis=1)


    return formatted_table
