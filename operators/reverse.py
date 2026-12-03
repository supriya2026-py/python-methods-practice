#write a program on 101010101010 move all zeros to left and all 1s to right

num = "101010101010"

zeros = num.count("0")
ones = num.count("1")

result = "0" * zeros + "1" * ones
print("original:", num)
print("result:", result)