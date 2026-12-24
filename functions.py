#functions:
'''1)a function is a block of organized  reuseable code and that is used to perform a single or multiple tasks
2)python gives inbult function like print,you can make your own function also and
these are called user defined functions
3)function blocks begin with the keyword def followed by the function name and parantasis(())'''
'''
a=10
b=20
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=100
b=200
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)
a=1000
b=2000
print("the sum is",a+b)
print("the diff is",a-b)
print("the product is",a*b)'''

'''def calculate(a,b):
    print("the sum is",a+b)
    print("the diff is",a-b)
    print("the product is",a*b)
calculate(10,20)
calculate(100,200)
calculate(1000,2000)'''

'''def calculate(a,b):
    print("the intdivision is",a//b)
    print("the power is",a**b)
    print("the moddiv is",a%b)
calculate(1,2)
calculate(10,20)
calculate(11,22)'''

'''def add(a,b)
        print(a+b)
    add(10,20)'''
'''
while True:
    def cal()
        a=int(input("a value"))
        b=int(input("b value"))
        print(a+b)
    cal()'''


'''def cal()
    a=int(input("a value"))
    b=int(input("b value"))
    print(a+b)
    cal()#recurseive function
cal()'''

'''def fullname():
    fname=input("first name")
    lname=input("last name")
    print((fname+" "+lname).title()) 
fullname()'''

#keyword and positional arguments
'''def Details(id,name,mailid):
    id=10
    name="anjali"
    mailid="anjali@1233"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''

'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details(id=20,name="preeth",mailid="p@gmail.com")
Details(id=30,name="anju",mailid="a@gmail.com")
Details(40,"bhavani","b@gmail.com")
Details("hema","h@gmail.com",50)
Details(name="usha",mailid="u@gmail.com",id=60)'''

#name,designation,salary

'''def employee(name,designation,salary):
    name="mohan"
    designation="manager"
    salary=ArithmeticError
    print(id,name,mailid)
    print(name,designation,salary)
employee(name="name",designation="designation",salary="salary")
employee(name="anju",designation="python developer",salary=500000)
employee(name="anu",designation="full stack developer",salary=700000)
employee(name="hema",designation="data analist",salary=800000)'''


#default arguments
'''def Grocery(item,price):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("rice",2000)'''

'''def Grocery(item="sugar",price=100):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery()'''

'''def Grocery(item,price=200):
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery("dhal")'''

'''def Grocery(item="ghee",price):
    non default arg follows default arg
    print("item is %s" %item)
    print("price is %.2f" %price)
Grocery(500)'''


#bakery
#cake,price,qty

'''def bakary(cake="red velvet",price=100,qty="1kg"):
    print("cake is %s" %cake)
    print("price is %.2f" %price)
    print("qty id %s" %qty)
bakary()'''
#task using for loop
'''n=int(input("enter the number"))
for i in range(1,11):
    print(n,"x",i,"=",n*i)'''

'''n=int(input("enter the number"))
for i in range(10,0,-1):
    print(n,"x",i,"=",n*i)'''

#*arguments->it is used to unpack the elements

'''a=[2,3,4,5,6]
print(a)
print(*a)
'''
'''b=(6,7,8,9,10)
print(b)
print(*b)
'''
'''c={3,4,5,6,7,8}
print(c)
print(*c)'''

'''d={"name":"anju","year":2026}
print(d)
print(*d)'''

'''a="codegnan"
print(a)
print(*a)'''

'''a="codegnan it solutions"
print(*a)
'''
'''d=[5+9j]
print(*d)'''

'''a,b,c=2,3,4,5,6,7,8,9,10,11,12
print(a)
print(b)
print(c)#error
'''
'''*a,b,c=2,3,4,5,6,7,8,9,10,11,12
print(*a)
print(b)
print(c)
'''
'''a,b,c=2,3,4
print(a)
print(b)
print(c)
'''
'''a,b,c="codegnan"
print(a)
print(b)
print(c)#error
'''
'''a,b,c="cod"
print(a)
print(b)
print(c)
'''
'''*a,b,c="codegnan"
print(*a)
print(b)
print(c)'''


#variable length arguments
#variable length arguments are automatically stores in tuple and we use *arguments

'''def check(*a):
    print(a)
    print(type(a))
check()
check(3,4,5,6,7,8)
b=[4,5,6,7,8,9]
check(*b)
c=(5,6,7,8)
check(*c)
d={8,9,10,11,12}
check(*d)
e={"name":"anju","year":2026}
check(*e)'''


'''pdef check1(*a):
    d=2
    print(a)
    print(type(a))
    for i in a:
        d=d+i
        print(d)
check1()
check1(2,3,4,5,6,7)
check1(2,3,4,2.3,4.3)
check1(2,3,4,2.3,4.3,"anju")'''

'''def check1(*a):
    d=2
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6,7)
check1(2,3,4,2.3,4.3)
check1(2,3,4,2.3,4.3,"anju")'''

'''a=input("enter the key and value")
b=dict(i.split(":") for i in a.split(",")
print(b)'''
'''while True:
    n=int(input())
    for i in range(1,n):
        for j in range(i):
            print(n,end=" ")
            n+=1
        print()
'''
'''def fun(a):
    n=int(input())
    print(a+n)
fun(5)'''

#fibonacci

'''def Fib(n,a,b):
    for i in range(n):
        print(a)
        a,b=b,a+b
Fib(10 ,0,1)'''

'''def fib(n,a,b):
    if n==6:
        return 
    else:
        
        print(a)
        fib(n+1,b,a+b)
fib(1,0,1)'''

'''def Number(a,b,n=1):
    if n==6:
        return 
    else:
        
        print(a)
        Number(b,a+b,n+1)
Number(0,1)'''


#recursition
'''
def Number(n):
    if n==10:
        return
    else:
        print(n)
        Number(n+1)
Number(1)
#reverse 10 to 1
def Number(n):
    if n==1:
        return
    else:
        print(n)
        Number(n-1)
        
Number(10)'''
#another method for reverse
'''def Number(n):
    if n==5:
        return n
    else:
        Number(n-1)
        print(n)
        
Number(10)'''

#factorial

'''def factorial(n):
    if n==1:
        return n
    else:
        return n*factorial(n-1)
result=factorial(5)
print(result)

def factorial(n):
    if n==1:
        return n
    else:
        return n*factorial(n-1)
factorial(5)'''





#patterns


'''n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(i):
        print("*",end="")
    print()


n=4
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(i+1):
        print("*",end="")
    print()
n=4
for i in range(n,0,-1):
    for j in range(i-1):
        print(" ",end="")
    for k in range(n-i+1):
        print("*",end="")
    print()
'''
'''n=4
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()'''


'''n=4
for i in range(n):
    for j in range(n):
        print("*",end="")
    print()'''

'''n=4
for i in range(4,0,-1):
    for j in range(i):
        print("*",end="")
    print()

n=4
for i in range(1,n+1):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()'''


'''n=5
for i in range(n,0,-1):
      for i in range(i):
               print("*",end="")
      print()'''

'''x = ["john", "python", "java", "oracle"]
y = [i[0].upper()+i[1:-1] + i[-1].upper() for i in x]
print(y)
z=[i[::-1] for i in x]
print(z)
print(x[::-1])
a=[1,7,9,4,2,1,7,9]
y = [i for i in a if a.count(i) == 1]
print(y)



a = input("Enter first string: ")
b = input("Enter second string: ")

if len(a) == len(b):
    for i in a:
        if a.count(i) != b.count(i):
            print("Not Anagram")
            break
    else:
        print("Anagram")
else:
    print("Not Anagram")'''


'''
a = input("Enter first string: ").lower().replace(" ", "")
b = input("Enter second string: ").lower().replace(" ", "")
if sorted(a)==sorted(b):
    print("anagram")
else:
    print("not anagram")'''



'''a = input("Enter first string: ")
b = input("Enter second string: ")
if sorted(a)==sorted(b):
    print("anagram")
else:
    print("not anagram")'''

'''a=input()
b=""
for i in range(len(a)-1,-1,-1):
    b=b+a[i]
print(b)
'''
'''import math
a=int(input())
print(math.factorial(a))'''


'''def factorial():
    a=int(input())
    fact=1
    for i in range(1,a+1):
        fact=fact*i
    print("fact",fact)
factorial()'''


'''def prime():
    n=int(input())
    if n<=1:
        print("not prime")
    for i in range(2,n):
        if n%i==0:
            print("not prime")
    else:
        print("prime")
prime()'''

'''a='1234'
print(a[::-1])'''

n = 1234
rev = 0

while n > 0:
    n=n//10
    r = n % 10
   
    rev = rev * 10 + r
    

print(rev)
