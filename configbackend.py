DB_PATH = "stocks.db"
TICKER_CSV = "ticker.csv"
SMA_PERIOD = [9, 20, 50, 200]

# columns of ticker.csv
index = ['currency', 'exchange', 'dividendYield', 'shortName', 'marketCap', 'longName', 'fiftyTwoWeekHigh',
         'fiftyTwoWeekLow', 'epsTrailingTwelveMonths', 'epsForward', 'epsCurrentYear', 'priceEpsCurrentYear',
         'bookValue', 'forwardPE', 'priceToBook', 'symbol',  'averageAnalystRating', 'trailingPE', 'earningsTimestamp',
         'regularMarketTime']
# rename columns
rename_columns = {
    "currency": "currency",
    "exchange": "exchange",
    "dividendYield": "dividend_yield",
    "shortName": "short_name",
    "marketCap": "market_cap",
    "longName": "long_name",
    "fiftyTwoWeekHigh": "high_52w",
    "fiftyTwoWeekLow": "low_52w",
    "epsTrailingTwelveMonths": "eps_ttm",
    "epsForward": "eps_forward",
    "epsCurrentYear": "eps_current_year",
    "priceEpsCurrentYear": "price_eps_current_year",
    "bookValue": "book_value",
    "forwardPE": "forward_pe",
    "priceToBook": "price_to_book",
    "symbol": "Ticker",
    "averageAnalystRating": "analyst_rating",
    "trailingPE": "trailing_pe",
    "earningsTimestamp": "earnings_timestamp",
    "regularMarketTime": "regular_market_time"
}
