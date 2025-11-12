class myClass:
    def __init__(self,name,height,age=18):     #default constructor
        self.name = name
        self.height = height
        self.age = age

    def greet(self):
        print("Hello " + self.name + "!" + "  Height: " + str(self.height) + " Age: " + str(self.age))

    def publicName(self,weight,eyes):
        self.name = "Public"
        self.weight = weight
        self.eyes = eyes

    def protectedName(self):
        self._protectedName = "Protected"

    def privateName(self):
        self.__privateName = "Private"


p1 = myClass("Winston",170,25)            #Default Constructor
p2 = myClass("Aaron",180)
p1.age = 34                                #modifying age property
p1.greet()
p2.greet()


p1.publicName(130,25)
print(p1.name,p1.weight,p1.eyes)         #PUBLIC

p1.protectedName()
print(p1._protectedName)                   #PROTECTED

p1.privateName()
print(p1._myClass__privateName)            #PRIVATE, can be accessed if include _class, but DONT DO THIS
