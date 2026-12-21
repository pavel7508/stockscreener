import yfinance as yf
import inspect
import pandas as pd
from math import ceil
from financialanalyst import growth, get_signal


def count_EMA(history):
    history['EMA9'] = history['Close'].ewm(span=9, adjust=False).mean()
    history['EMA20'] = history['Close'].ewm(span=20, adjust=False).mean()
    history['EMA50'] = history['Close'].ewm(span=50, adjust=False).mean()
    return history

def count_relative_volume(history):
    relativeVolume = history['Volume'].iloc[-1] / history['Volume'].iloc[-21:-1].mean()
    return relativeVolume


def count_RSI(history, period=14):

    history['diff'] = history['Close'].diff()
    ######
    diff = list(history["diff"].iloc[-14:])
    increase = list(i for i in diff if i >= 0)
    increase_avg = sum(increase) / period
    decrease = list(i for i in diff if i < 0)
    decrease_avg = sum(decrease) / period
    rs = increase_avg / abs(decrease_avg)

    RSI = round(100 - 100 / (1 + rs), 2)
    print(RSI)

    return RSI

query = yf.EquityQuery(
    "AND",
    [
        yf.EquityQuery("gt", ["lastclosemarketcap.lasttwelvemonths", 2_000_000_000]),
        yf.EquityQuery("lt", ["lastclosemarketcap.lasttwelvemonths", 6_000_000_000_000]),
        yf.EquityQuery("is-in", ["exchange", "NMS", "NYQ"])

    ],

)

result = yf.screen(query, size=250)

count = ceil(result["total"]/result["count"])

all_results = []

for i in range(0, count + 1):
    offset = i * 250
    result = yf.screen(query, size=250,offset = offset)
    all_results.extend(result["quotes"])


df = pd.DataFrame(all_results)

df = df[
    (df["regularMarketPrice"] > 20) &
    (df["averageDailyVolume3Month"] > 1_000_000) &
    (df["regularMarketPrice"] > df["twoHundredDayAverage"])
]
def selection_reversal_ticker(df1):
    selected_tickers = []
    for ticker in df1["symbol"]:
        history = yf.download(ticker, period="3mo", interval="1d", auto_adjust=False)

        history = count_EMA(history)

        last = history.iloc[-1]

        condition = (
             (last['Close'].iloc[0] > last['EMA9'].iloc[0] ) &
             (last['EMA9'].iloc[0] > last['EMA20'].iloc[0]) &
             (last['EMA9'].iloc[0] < last['EMA50'].iloc[0]))

        print(ticker, condition)

        if condition:
            relativeVolume = count_relative_volume(history)
            RSI = count_RSI(history)
            revenue_growth_QoQ = growth(ticker)
            signalQoQ = get_signal(revenue_growth_QoQ)
            revenue_growth_YoY = growth(ticker, -2)
            signalYoY = get_signal(revenue_growth_YoY)

            selected_tickers.append({
                'Ticker': ticker,
                'Open': last['Open'].iloc[0],
                'Close': last['Close'].iloc[0],
                'EMA9': last['EMA9'].iloc[0],
                'EMA20': last['EMA20'].iloc[0],
                'EMA50': last['EMA50'].iloc[0],
                "RSI14": RSI,
                'Volume': last['Volume'].iloc[0],
                'Rel. Vol.': round(float(relativeVolume), 2),
                'Rev. QoQ %': revenue_growth_QoQ,
                'QoQ': signalQoQ,
                'Rev. YoY %': revenue_growth_YoY,
                'Yoy': signalYoY

            })
    return selected_tickers

selected_tickers = selection_reversal_ticker(df)
selected_df = pd.DataFrame(selected_tickers)
#print(selected_df)







