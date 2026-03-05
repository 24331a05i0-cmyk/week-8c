tuple_list = [(1, 5), (3, 2), (4, 8), (2, 1)]
sorted_list = sorted(tuple_list, key=lambda x: x[-1])
print("Original List:", tuple_list)
print("Sorted List:", sorted_list)
