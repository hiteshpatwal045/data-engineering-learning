try:
  a = 1//0
except Exception as e:
  print(f"Err Msg: {e}")
else:
  print(a)
finally:
  print(f"Try Except Completed")