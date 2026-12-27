from functools import wraps

def dec2(func):
  @wraps(func)
  def wrapper(*args,**kwargs):
    print(f"Calling : {func.__name__} Func")
    return func(*args,**kwargs)
  return wrapper

@dec2
def add(a,b):
  return a+b

print(add(10,20))