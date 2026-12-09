#create a decorator that print a message 

def message(func):
  def wrapper():
    print("welcome priya")
    func()
    print("thank you!")
  return wrapper

@message
def hello():
    print("this is my name")

hello()
