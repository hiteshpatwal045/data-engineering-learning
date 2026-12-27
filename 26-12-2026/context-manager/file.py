import time

class Demo:

  def __enter__(self):
    print("entered")
    return self

  def __exit__(self, *args):
    print("Exited")
    return self

  def hello(self):
    return "Hello World"

  def time(self):
    s = (f"Today Date: {time.strftime("%d-%m-%Y")}")
    return s

with Demo() as msg:
  print(msg.hello())
  print(msg.time())