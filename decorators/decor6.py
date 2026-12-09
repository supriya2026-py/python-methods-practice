#decorator with arguments _args, _*kwargs
def my_decorator(func):
    def wrapper(*args, **kwargs):               #args = it can take any number of normal values. Like 10, 20
        print("Before calling")                 #*_kwargs = it can take any number of name=value. Like a=10, b=20
        result = func(*args, **kwargs)
        print("After calling")                       #Prints AFTER add() finishes.
        return result                           #Return the answer 30 back to main code.
    return wrapper                         #Return wrapper, not call it.Now add becomes wrapper.

@my_decorator                          #Means: add = my_decorator(add)
def add(a, b):                              #Your normal function. a=10, b=20, returns 30.
    return a + b

print(add(10, 20))
