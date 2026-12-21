import pandas as pd
import duckdb as db

def get_recovery_stocks(database):
    recovery_stocks = """SELECT Date,Ticker,Close,
                                      ROUND(change_1D,2) AS change_1D,
                                      ROUND(change_3D,2) AS change_3D,
                                      ROUND(change_5D,2) AS change_5D,
                                      ROUND(change_1M,2) AS change_1M,
                                      Volume,ROUND(Relative_Volume,2) AS Relative_Volume
                                      from stock_indicators where (change_1D > 0 and change_5D < 0)
                                      order by change_1D DESC """

    return database.execute_query(recovery_stocks).df()

def get_bullish_reversals(database):
    reversal_stocks = """SELECT Date,Ticker,Close,
                                LAG(Close,2) OVER (PARTITION BY Ticker ORDER BY Date) AS Close_3D
                                from stocks 
                                 QUALIFY ROW_NUMBER() OVER(PARTITION BY Ticker ORDER BY Date DESC)=1"""
    return database.execute_query(reversal_stocks).df()
