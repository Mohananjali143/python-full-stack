#module,librery,package
'''
module:a module is a single python file it consists python code
    *) it contains fun,classes,and varibles
    *) examples of modules such as math.py ,random.py,and mymodule.py
package:a package is a collection of modules
    *) it contains __init__.py file
    *) examples of package
    *) numpy,pandas and django
lybrery:a lybreri can consist of both modules and packages
*) examples of lybrey such as numpy,mathplotlit,pandas

#note:
1)every python file is a module and import is a keyword
2)every python file is saved internally with variable name as __main__'''



'''a = ["Python", "Java", "C"]

for i, j in enumerate(a):
    print(i, j)'''

n=int(input())
b=[]
for i in range(n):
    a=int(input())
    b.append(a)
print(sum(b))
print(max(b))
print(min(b))


