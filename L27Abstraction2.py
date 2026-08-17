
class Jobs():
    def help (self):
        pass

#Child

class Firefighter(Jobs):
    def help (self):
        print("I take out fire")

class Teacher(Jobs):
    def help (self):
        print("I teach childrens")

class Doctor(Jobs):
    def help (self):
        print("I heal people")

firefighter=Firefighter()
firefighter.help()

teacher=Teacher()
teacher.help()

doctor=Doctor()
doctor.help()

























































