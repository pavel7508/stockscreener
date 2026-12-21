import duckdb as db
from configbackend import DB_PATH, rename_columns, TICKER_CSV
from duckdb_queries import build_indicators_query

class StockDatabase:

    def __init__(self, db_path=DB_PATH):
        self.db_path = db_path
        self.connection = None

    def connect(self):
        self.connection = db.connect(self.db_path)

    def execute_query(self, query):
        return self.connection.execute(query)

    def create_table_stocks(self, df_olhc):
        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS 
             stocks AS
            SELECT * FROM df_olhc
        """)

    def create_table_stocks_info(self, ticker_csv=TICKER_CSV, rename_columns=rename_columns):
        columns = ", ".join(
            f'"{old}" AS "{new}"'
            for old, new in rename_columns.items()
        )

        self.connection.execute(f"""
            CREATE  TABLE IF NOT EXISTS stock_info AS 
            SELECT {columns} FROM read_csv(?)""", [ticker_csv])

    def create_table_indicators(self):
        query = build_indicators_query()
        self.connection.execute(f""" CREATE OR REPLACE TABLE stock_indicators AS {query}""")

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None
