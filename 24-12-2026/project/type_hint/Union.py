from typing import Optional, Union, Any, Literal

b: Optional[Union[str, bool, None, int]] = 123.12
print(b)

# or we can use | operator
c : Optional[str | bool | None | int] = 123.1
print(c)


d : str | bool = True
print(d)


val1 : Any = "Hitesh Patwal"
val2 : object = "df"

print(val1.upper())
print(val2.upper())


z : Literal["Hitesh1","Hitesh2"] = 1234
print(z)