class MathError(Exception):
  pass


def rec():
  try:
    # return 10
    a = 10 // 0
    print(a)
  except ZeroDivisionError as e:
    print(f"Here is the error args => {e.__traceback__}")
    print(e)
    # raise MathError("Denominator should > 0") from e
  # finally:
  #   a = 12
  #   print("abc")
  #   return a

# print(rec())
rec()