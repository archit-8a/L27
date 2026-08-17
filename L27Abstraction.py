#Parent class has many children classes,every child is using the same function but the 
#output is different

class Animal():
    def move(self):
        pass

#child class -

class Snake(Animal):
    def move (self):
        print("I can slither")

class Dog(Animal):
    def move (self):
        print("I can jump")

class Human(Animal):
    def move (self):
        print("I can run and walk")

class Lion(Animal):
    def move (self):
        print("I can roar very loudly")

snake=Snake()
snake.move()

dog=Dog()
dog.move()

human=Human()
human.move()

lion=Lion()
lion.move()




































