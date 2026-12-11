import calculator

print("1. add")
print("2. sub")
print("3. mul")
print("4. div")
option = int(input("enter ur option"))
a = int(input("enter number"))
b = int(input("enter number"))
if option == 1:
    print(calculator.add(a, b))
elif option == 2:
    print(calculator.sub(a, b))
elif option == 3:
    print(calculator.mul(a, b))
elif option == 4:
    print(calculator.div(a, b))
else:
    print("choice is invalid")