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

"""
(at 1st)@dec1 call -> run everything before the functional call
call @dec2
(at 2nd)@dec2 call -> run everything before the functional call
call -> actuall function call
(at 2nd)@dec2 call -> run remaining calls after the call
call back
(at 1st)@dec1 call -> run remaining calls after the call
"""