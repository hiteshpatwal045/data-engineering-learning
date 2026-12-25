from collections.abc import Callable

def add(a: int, b: int) -> int:
  return a + b

def calculate(
    operation: Callable[[int,int],int],
    x: int,
    y: int
) -> int:
  return operation(x,y)

a = calculate(add,10,12)
print(a)