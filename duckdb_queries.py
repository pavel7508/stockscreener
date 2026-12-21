import pandas as pd
import duckdb as db
from configbackend import SMA_PERIOD

def get_performance():

    performance_sql = """WITH price_history AS (
    SELECT Date,Ticker,Close,Volume,
           LAG(Close,1) OVER(PARTITION BY Ticker ORDER BY Date) AS Close_1D,
           LAG(Close,3) OVER(PARTITION BY Ticker ORDER BY Date) AS Close_3D,
           LAG(Close,5) OVER(PARTITION BY Ticker ORDER BY Date) AS Close_5D,
           LAG(Close,21) OVER(PARTITION BY Ticker ORDER BY Date) AS Close_1M,
           ROW_NUMBER() OVER(PARTITION BY Ticker ORDER BY Date DESC) AS rn,
           AVG(Volume) OVER(PARTITION BY Ticker ORDER BY Date ROWS BETWEEN 20 PRECEDING AND 1 PRECEDING ) AS Avg_vol_20D
           from stocks),
           performance AS(SELECT Date,Ticker,Close,Volume,
           (Close - Close_1D)/Close_1D*100 AS change_1D,
           (Close - Close_3D)/Close_3D*100 AS change_3D,
           (Close - Close_5D)/Close_5D*100 AS change_5D,
           (Close - Close_1M)/Close_1M*100 AS change_1M,
           (Volume/Avg_vol_20D) as Relative_Volume
           from price_history  where rn = 1)
           SELECT * from performance                     
    """
    return performance_sql

def get_SMA():
    query_list = []
    sma_columns = []
    for i in SMA_PERIOD:
        query_list.append(generate_sma(i))
        sma_columns.append(f"SMA_{i}")
    stocks_with_sma_sql = f""" WITH sma_history AS (SELECT Date,Ticker,Close,
                                ROW_NUMBER() OVER(PARTITION BY Ticker ORDER BY Date DESC) AS rn,{','.join(query_list)}
                                from stocks)SELECT Date,Ticker,Close, {','.join(sma_columns)}
                                from sma_history WHERE rn = 1 """
    return stocks_with_sma_sql

def generate_sma(period):
    preceding = period - 1
    sma_query = (f"COUNT(Close) OVER(PARTITION BY Ticker ORDER BY Date ROWS BETWEEN {preceding} "
                 f"PRECEDING AND CURRENT ROW ) AS Pocet_{period} ,"
                 f"CASE WHEN  Pocet_{period} = {period} THEN AVG(Close) "
                 f"OVER(PARTITION BY Ticker ORDER BY Date ROWS BETWEEN {preceding} PRECEDING AND CURRENT ROW ) "
                 f"ELSE NULL END AS SMA_{period} ")
    return sma_query


def build_indicators_query():
    performance_sql = get_performance()
    sma_sql = get_SMA()
    sma_columns = [f"s.SMA_{i}" for i in SMA_PERIOD]
    query = f""" WITH performance_data AS ({performance_sql}),
                      sma_data AS ({sma_sql})
                      SELECT p.*,{",".join(sma_columns)} 
                      from performance_data p LEFT JOIN sma_data s 
                      ON p.Ticker = s.Ticker AND
                      p.Date = s.Date """
    return query

