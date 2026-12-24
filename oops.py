#oops syntax
'''class classname():
    #attributes
    name="codegnan"
    year=2018
    def fname(method_name):
        print("statements")
a=classname()
print(dir(a))
a.fname()
#------------------------------------------
1.a class contains attributes or variables or methods or functions that can manipulate the data
2.an object is an initiaction of a class
3.a class is the blueprint of an object
4.methods are functions and define inside the body of the class


4-pillers of oops


1.polimorfisum->4 types
    1.operatoer overloading
    2.operator overriding
    3.method overloading
    4.method overriding
2.inheritance->5 types
    1.single inheritance
    2.multipel
    3.multi level
    4.hierarchical
    5.hybrid
    6.super()
3.encapsulation->3 types
    1.public data
    2._protected
    3.__pravite
4.abstraction->2 types
    1.abstract class
    2.abstract method'''


#class declaration
'''class Details():
    name="pooja"
    age=28
    place="vja"
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.display()
'''

#object instantitation
'''class Details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.data("rajesh",22,"vja")
a.data("anjali",22,"vja")
a.display()
a.display()
b=Details()
b.data("kowshik",22,"vja")
b.display()
c=Details()
c.data("anju",21,"hyd")
c.display()'''

#constructor

'''class Details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details("manikanta",23,"hyd")
print(dir(a))
a.display()'''

'''class Details():
    #creating a constructor
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
a=Details(input(),int(input()),input())
print(dir(a))
a.display()'''

'''class Details():
    #creating a constructor
    def __init__(self):
        self.name=input()
        self.age=int(input())
        self.place=input()
    def display(self):
        print(self.name,self.age,self.place)
a=Details("manikanta",23,"hyd")
print(dir(a))
a.display()'''

#difference b/w _and __

'''when user wants to create a variable with __ our python interpreter treats it as a
special variable to avoid name conflicts with methods and inner class'''
'''class employee():
    def __init__(self):
        self.name="anju"
        self._mailid="anju@123"
        self.__salary=10000#private variable
a=employee()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)#error
print(a._employee__salary)'''


'''class employee():
    def __init__(self):
        self.name="anju"
        self._mailid="anju@123"
        self.__salary=10000#private variable

class employee1():
    def __init__(self):
        self.name="hema"
        self._mailid="hema@123"
        self.__salary=20000#private variable

class employee2():
    def __init__(self):
        self.name="kali"
        self._mailid="kali@123"
        self.__salary=30000#private variable
a=employee()
print(dir(a))
print(a.name)
print(a._mailid)
#print(a.__salary)#error
print(a._employee__salary)
b=employee1()
print(dir(b))
print(b.name)
print(b._mailid)
#print(a.__salary)#error
print(b._employee1__salary)
c=employee2()
print(dir(c))
print(c.name)
print(c._mailid)
#print(a.__salary)#error
print(c._employee2__salary)'''



#polymorphism
#operator overloading
'''a=3
b=6
print(a+b)
print(a.__add__(b))
print(a.__add__(10))
print(a.__sub__(1))
print(a.__mul__(6))
#print(a.__div__(2))#error
print(a.__pow__(2))
print(a.__ge__(1))
print(a.__le__(5))
print(a.__eq__(9))
a=[1,2,3,4,5,6];b=[5,6,7,8,9,10]
print(a+b)
print(a.__add__(b))
print(a.__getitem__(4))
print(b.__getitem__(5))#indexing
a="code";b="gnan"
print(a+b)
print(a.__add__(b))
a="python";b="course"
print(a.__add__(" "+b))
a="anjali";b="kolusu"
print(a.__add__(" "+b).title())
print("hello".__add__(" "+"python"))'''

#operator overriding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(5)
y=B(4)
#x=5
#y=4
print(x+y)'''

#method overloading
'''class new():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print("the sum is",a+b+c)
        elif a!=None and b!=None:
            print("the product is",a*b)
        else:
            print("program ends.")
x=new()
x.sum()
x.sum(3,4)
x.sum(4,5,6)'''

'''class new():
    def sum(self,a=4,b=5,c=6):
        if a!=5 and b!=6 and c!=7:
            print("the sum is",a+b+c)
        elif a!=8 and b!=9:
            print("the product is",a*b)
        else:
            print("program ends.")
x=new()
x.sum()
'''
'''class new():
    def sum(self,a=4,b=5,c=6):
        if a!=4 and b!=6 and c!=7:
            print("the sum is",a+b+c)
        elif a!=8 and b!=9:
            print("the product is",a*b)
        else:
            print("program ends.")
x=new()
x.sum()'''

#method overriding
'''class Animal():
    def speak(self):
        print("animals can make sounds")
class Dog():
    def speak(self):
        print("dog can barks")
a=Animal()
b=Dog()
a.speak()
b.speak()
'''
#vehicle
'''
class bike():
    def vehicle(self):
        print("bike runs with petrol")
class car():
    def vehicle(self):
        print("car r

        uns with desial")
a=bike()
b=car()
a.vehicle()
b.vehicle()'''


#inheritance
#sigle inheritance
'''class RBI():
     cash=100000
     def available_cash(cls):
         print("available cash is",cls.cash)
         print("available cash is",RBI.cash)
class HDFC(RBI):
    cash=50000
    def new_cash(cls):
        print("new cash is",cls.cash+cls.cash)
        print("new cash is",cls.cash+RBI.cash)
a=HDFC()
a.available_cash()
a.new_cash()
'''
#multiple inheritance

'''class father():
    height=55
    def father_height(cls):
        print("father height is",cls.height)
class mother():
    weight=60
    def mother_weight(cls):
        print("mother weight is",cls.weight)
class kid(mother,father):
    Dob="2/3/2005"
    def dob_kid(cls):
        print("Dob of kid is",cls.Dob)
        print("father height is",father.height)
        print("mother weight is",mother.weight)
a=kid()
a.father_height()
a.mother_weight()
a.dob_kid()'''

#multilevel inheritance

'''class grandparent():
    def gfather(cls):
        print("grandfather got land 3 acres")
class parent(grandparent):
    def parents(cls):
        print("parents got house 100 sqft")
class child(parent):
    def childs(cls):
        print("child got bike vespa")
        
a=child()
a.gfather()
a.parents()
a.childs()'''

#hierarchical

'''class Parent:
    def display(self):
        print("Parent class")

class Child1(Parent):
    def show1(self):
        print("Child 1")

class Child2(Parent):
    def show2(self):
        print("Child 2")

a = Child1()
b = Child2()

a.display()
a.show1()

b.display()
b.show2()'''


'''class employee():
    def company(self):
        print("codegnan it solutions")
class trainer(employee):
    def teaching(self):
        print("trainer teach the code")
class developer(employee):
    def develop(self):
        print("developer develops the code")
a=trainer()
b=developer()
a.company()
a.teaching()
b.company()
b.develop()'''


#hybrid

'''class person():
    def details(self):
        print("anjali")
class trainer(person):
    def teaching(self):
        print("trainer teach the code")
class student(person):
    def study(self):
        print("student comes for learning")
class program_manager(trainer,student):
    def manage(self):
        print("manages the all students")
    
a=program_manager()
a.details()
a.teaching()
a.study()
a.manage()'''

#super()
'''class parent():#super class
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class child(parent):#sub class
    def __init__(self,name,age):
        super().__init__(name)
        self.age=age
        print("child constructor")
a=child("pooja",28)
print(a.name)
print(a.age)'''

#encapsulation
#combain multiple units into single unit is know it as a encapsulation
#public data
'''class A():
    publicdata=100
    def module1(self):
        print(self.publicdata)
class B(A):
    def module2(self):
        print(self.publicdata)
obj=B()
obj.module1()
obj.module2()'''

#_protected data
'''class A():
    _protecteddata=100
    def module1(self):
        print(self._protecteddata)
class B(A):
    def module2(self):
        print(self._protecteddata)
obj=B()
obj.module1()
obj.module2()'''

#__privatedata()
'''class A():
    __privatedata="anjali"
    def method1(self):
        print(self.__privatedata)
class B(A):
    def method2(self):
        print(self._A__privatedata)
obj=B()
obj.method1()
obj.method2()'''


#abstraction
#hideing unnessery information from user is called abstraction
'''->two types
1.abstract class-> one or more abstract method is called abstract class
2.abstract method-> a method is decleared with out implementation is called abstract method'''

'''class A():
    def method1(self):
        pass
obj=A()
obj.method1()'''

'''class A():
    def method1(self):
        print("data")
obj=A()
obj.method1()'''

'''from abc import ABC,abstractmethod
class A():
    def method1(self):
        print("python course")
obj=A()
obj.method1()'''

'''from abc import ABC,abstractmethod
class A(ABC):
    def method1(self):
        print("python course")
obj=A()
obj.method1()'''

'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        print("python course")

obj=A()
obj.method1()'''

'''
from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("python course")
    @abstractmethod
    def method3(self):
        pass
class B(A):
    def method1(self):
        print("mysql")
    def method3(self):
        print("flask")
obj=B()
obj.method1()
obj.method2()
obj.method3()
#pass by value:
#a copy of the value is pass to the function changes made inside the function donot effect the original variable

def data(x):
    x=10
    print("inside value is",x)
x=100
data(x)
print("outside value is",x)
#pass by referance
#the function recives a referance to the same object changes made to a mutable object can effect the original object
def check(a):
    a=50
    print("inside value is",a)                                               
b=[10,20,30,]
check(b)
print("outside value is",b)
'''

#project
pip install gtts
pip install speechrecognition
pip install playsound==1.2.2
pip install pyaudio


