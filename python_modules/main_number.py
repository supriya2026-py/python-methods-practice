from number_check import *
n = int(input("enter a number: "))
print("even", is_even(n))
print("odd", is_odd(n))
print("prime", is_prime(n))

if is_even(n):
    print(n, "is Even")
else:
    print(n, "is odd")

if is_prime(n):
    print(n, "is prime")
else:
    print(n, "is not prime")
