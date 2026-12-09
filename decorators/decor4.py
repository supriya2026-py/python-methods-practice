#find how much time a function takes

import time

def timer(func):                                  #this is our decorator
    def wrapper():                                #inner function
        start = time.time()                         #start the stopwatch
        func()                                       #original function
        end = time.time()                                #stop the stopwatch
        print("Time taken:", end - start)           #print how much time function took
    return wrapper

@timer
def slow_work():
    time.sleep(2)
    print("Work Done")

slow_work()