
# multiple classes having the same functions but different outputs

class Square:
    def __init__(self,side):
        self.side=side


    def area(self):
            print("The area of a square is",self.side*self.side)


    def peri(self):
        print("The perimeter of a square is",self.side*4)     

class Circle:
    def __init__(self,radius):
          self.radius=radius

    def area(self):
         print("The area of a circle is",3.142*self.radius*self.radius)

    def peri(self):
        print("The perimeter of a circle is",2*3.142+self.radius)


sq=Square(2)
sc=Square(10)
cr=Circle(2)
cc=Circle(10)

for i in (sq,sc,cr,cc):
     i.area()

print()
            
for i in (sc,sq,cc,cr):
    i.peri()










