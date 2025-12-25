from main import *
paths = list_to_path(adj_list)
print("Adjacency List:", paths)
new_list = path_to_list(paths)
print("Materialized Path:", new_list)
print("Проверка на правильность:", new_list == adj_list)
