
#two decorators on one function

def bold(func):                            #first decorator name is bold
    def wrapper():                         #inner function(inside bold)
        return "<b>" + func() + "</b>"     
    return wrapper                          #hello will becomes this wrapper

def italic(func):                            #sec decorator name is italic
    def wrapper():                           # this will do the extra work
        return "<i>" + func() + "</i>"       #html italic tag
    return wrapper

@bold
@italic                                    #bottom decorator runs first , top decorator runs last
def hello():                       
    return "Hello Priya"

print(hello())