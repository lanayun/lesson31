from abc import ABC,abstractmethod

class Animal(ABC):

    def move(self):
        pass

class Human(Animal):
    def move(Self):
        print("i can walk and run")

class Snake(Animal):
    def move(Self):
        print("i can crawl")

class Dog(Animal):
    def move(Self):
        print("i can bark")

class Lion(Animal):
    def move(Self):
        print("i can roar")

R = Human()
R.move()

K = Snake()
K.move()

S = Lion()
S.move()

X = Dog()
X.move()