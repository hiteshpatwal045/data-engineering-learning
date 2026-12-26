class UnderAgeException(Exception):
  pass

get = True
while get == True:
  try:
    age = int(input("Enter the age: "))
    if age < 18:
      raise UnderAgeException("You are too Young to Vote")
    get = False
    print("You can vote")
  except UnderAgeException as e:
    print(f"err msg: {e}")
