from typing import Optional

dir : dict[int, float | bool ] = {
  "age" : 12,
  "Name" : None
}

for key,value in dir.items():
  print(f"{key} : {value}")

# None
s : str | None = None
print(s)

#optional
name: Optional[None] = "Hitesh Patwal"
name = 12321.12
print(name)
name = "Hitesh Patwal"
print(name)

