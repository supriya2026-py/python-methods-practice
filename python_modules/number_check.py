#check number is even, odd, or prime

def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False

def is_odd(num):
    if num % 2 != 0:
        return True
    else:
        return False

def is_prime(num):
    if num <= 1:
        return False
    for i in range(3, num):
        if num % i == 0:
            return False
        return True
