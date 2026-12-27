from functools import wraps

def dec2(func):
  @wraps(func)
  def wrapper(*args,**kwargs):
    print(f"Calling : {func.__name__} Func")
    print(f"{func.__doc__}")
    return func(*args,**kwargs)
  return wrapper

@dec2
def add(a,b):
  """This function which takes 2 values and add 2 numbers"""
  return a+b

print(add(10,20))