import inspect
import screener_queries

routes = {}
for name, obj in inspect.getmembers(screener_queries):
    if inspect.isfunction(obj):
        routes[name] = obj


#print(routes)
