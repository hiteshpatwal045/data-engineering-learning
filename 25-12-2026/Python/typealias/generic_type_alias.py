from typing import TypeAlias, TypeVar

#Generic
type MyList[t] = list[t]

num : MyList = "Hello"
print(num)

type Res[t, s] = tuple[t, s]

info : Res[str, int] = ("Hitesh Patwal", 22)
print(info)



# Earlier before python 3.12 we use typealias and typevar together

T = TypeVar("T")
numeric1 : TypeAlias = list[T]
a : numeric1 = ["Hitesh1","Hitesh2","Hitesh3"]
print(a)
