from functools import wraps

def dec1(func):
  @wraps(func)
  def wrapper(*args,**kwargs):
    print("Entering dec1")
    func(*args,**kwargs)
    print("Exiting dec1")
  return wrapper

def dec2(func):
  @wraps(func)
  def wrapper(*args,**kwargs):
    print("Entering dec2")
    func(*args,**kwargs)
    print("Exiting dec2")
  return wrapper

def dec3(func):
  @wraps(func)
  def wrapper(*args,**kwargs):
    print("Entering dec3")
    func(*args,**kwargs)
    print("Exiting dec3")
  return wrapper


@dec1
@dec2
@dec3
def greet():
  print("Actual Funciton")

greet()