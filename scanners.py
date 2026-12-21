from StockDatabase import StockDatabase
from configbackend import DB_PATH
from router import routes


database = StockDatabase(DB_PATH)
database.connect()


#result = routes[selected_scanner](database)

database.close()







