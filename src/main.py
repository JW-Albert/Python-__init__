class Dog:
    def __init__(self, target: str = "預設的內容", toys: list[str] = []) -> None:
        self.target = target
        self.toys = toys # 可變類形 默認 是共享的
    def eat(self) -> None:
        print(f"eating {self.target}.")

myDog = Dog()
myDog.target = "人"
myDog.eat()
myDog.toys.append("球")
print("myDog.toys:", myDog.toys)

myDog2 = Dog()
print("myDog2.toys:", myDog2.toys)


class Cat:
    def __init__(self, target: str = "預設的內容", toys: list[str] | None = None) -> None:
        self.target = target
        if toys is None:
            self.toys = []
        else:
            self.toys = toys
    
    def eat(self) -> None:
        print(f"eating {self.target}.")

myCat = Cat()
myCat.eat()
myCat.toys.append("毛球")
print("myCat.toys:", myCat.toys)

myCat2 = Cat()
print("myCat2.toys:", myCat2.toys)

from typing import ClassVar
class Person:
    age: ClassVar[int] = 18
    toys: list[str]

    def __init__(self, name: str) -> None:
        self.name = name

    def eat(self) -> None:
        print(f"eating {self.name}.")

myPerson = Person("John")
myPerson.eat()
print("myPerson.age:", myPerson.age)
Person.age = 20
print("Person.age:", Person.age)