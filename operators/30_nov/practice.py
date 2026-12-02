# create a function to calculate factorialof a number

# def factorial(num):
#     result = 1
#     for i in range(1, num + 1):
#         result = result * i
#     return result

# print(factorial(5))
# print(factorial(6))
# print(factorial(4))

# create a function to check weather a number is prime.

# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True
    
# num = 7

# if is_prime(num):

#     print(num, "is prime")
# else:
#     print(num, "is not prime")



#creat a function with default arguments to calculate simple interest

# def simple_interest(principal, rate=5, time=1):
#     si = (principal * rate * time) / 100
#     return si
# print(simple_interest(1000))
# print(simple_interest(1000, 10))
# print(simple_interest(1000, 10, 3))


#create a function that accepts multiple arguments using *args and returns their sum.

# def add_numbers(*args):
#     return sum(args)

# print(add_numbers(3, 4, 5))
# print(add_numbers(2, 5, 8))


#Create a function that accepts keyword arguments using **kwargs and displays student details.

# def students_details(**kwargs):
#     for key in kwargs:
#         print(key, "=", kwargs[key])

# students_details(name="priya", age=25, city="bengalore", course="python") 

#Create a function that returns multiple values: sum, subtraction, multiplication, and division.

# def calculate(a, b):
#     add = a + b
#     sub = a - b
#     mul = a * b
#     div = a / b
#     return add, sub, mul, div

# a, s, m, d = calculate(20, 10)

# print("add:", a)
# print("sub:", s)
# print("mul:", m)
# print("div:", d)

#Create a function to check whether a string is a palindrome.

# s = input("enter string: ")
# if s == s[:: -1]:
#     print("palindrome")
# else:
#     print("not palindrome")

#Create a recursive function to calculate factorial.

# def factorial(n):

#     if n == 0 or n == 1:
#         return 1
    
#     else:

#         return n * factorial(n - 1)

# num = int(input("enter number: "))

# print("factorial is:", factorial(num))

# sum of digit of each number

# data = 123, 456, 789

# for num in data:
#     sum_of_digits = 0

#     for ch in str(num):

#      sum_of_digits += int(ch)

#     print(num, "->", sum_of_digits)

# create 2 sets of number find their union & intersection

set1 = {1, 2, 3, 4, 5, 6}
set2 = {4, 5, 6, 7, 8, 9}
union_set = set1.union(set2)
print("union:", union_set)

intersection_set = set1.intersection(set2)
print("intersection:", intersection_set)

#using while loop reverse the number

# num = 3456
# reverse = 0
# while num > 0:
#   last_digit = num % 10
#   reverse = reverse * 10 + last_digit
#   num = num // 10
# print("reversed number:", reverse)















