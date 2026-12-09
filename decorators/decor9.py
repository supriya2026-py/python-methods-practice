import time

def execution_time(func):             #this is our decorator
    def wrapper():                   #inner function
        start = time.time()           #start the stopwatch
        func()                      #original function
        end = time.time()          #stop the stopwatch
        print("Time taken:", end - start, "seconds")                       #print how much time 
    return wrapper

@execution_time
def print_numbers():
    for i in range(1, 100000):
        print(i)

print_numbers()




