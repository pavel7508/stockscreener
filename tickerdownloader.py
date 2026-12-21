import yfinance as yf
import time
import pandas as pd
from math import ceil

start = time.time()

query = yf.EquityQuery(
    "AND",
    [
        yf.EquityQuery("gt", ["lastclosemarketcap.lasttwelvemonths", 750_000_000]),
        yf.EquityQuery("lt", ["lastclosemarketcap.lasttwelvemonths", 6_000_000_000_000]),
        yf.EquityQuery("gt", [
            "eodprice", 10
        ]),
        yf.EquityQuery("gt", [
            "avgdailyvol3m", 500_000
        ]),
        yf.EquityQuery("is-in", ["exchange", "NMS", "NYQ"])

    ],

)
result = yf.screen(query, size=250)
total = result['total']
all_results = []

for offset in range(250, total,250):
    result = yf.screen(query, size=250, offset=offset)
    all_results.extend(result["quotes"])

ticker_download = pd.DataFrame(all_results)
print("Počet záznamů:", len(ticker_download))
print("Unikátní tickery:", ticker_download["symbol"].nunique())
ticker_download.to_csv("ticker.csv", index=False)

end = time.time()
print(ticker_download.columns)
print(f"Celková doba :{end - start:.2f} seconds")

tickers = ticker_download["symbol"].tolist()
batch_size = 100
ticker_list_olhc = []
start1 = time.time()

for i in range(0, len(tickers), batch_size):
    batch = tickers[i:i+batch_size]
    df = yf.download(
        tickers=batch,
        period="2y",
        interval="1d",
        group_by="ticker",
        auto_adjust=True,
        threads=10,
        timeout=30,
        progress=False
    )
    ticker_list_olhc.append(df)
end1 = time.time()
print(f"Celková doba :{end1 - start1:.2f} seconds")
df_olhc = pd.concat(
    [
        batch.stack(level="Ticker", future_stack=True)
             .reset_index()
        for batch in ticker_list_olhc
    ],
    ignore_index=True
)
