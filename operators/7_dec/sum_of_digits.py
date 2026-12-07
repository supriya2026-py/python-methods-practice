n = int(input("enter a number: "))
total = 0
for digit in str(n):
    total = total + int(digit)
    print("sum of digits:", total)