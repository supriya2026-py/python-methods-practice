my_list = [1, 2, 1, 2, 3, 4, 6, 8, 4]
for num in set(my_list):
  if my_list.count(num) > 1:
    print(num, "appears", my_list.count(num), "times")