def my_dec(func):
  def wrapper():
    print("Before Execution")
    func()
    print("After Execution")
  return wrapper

@my_dec
def greet():
  print("Hello World")

greet()