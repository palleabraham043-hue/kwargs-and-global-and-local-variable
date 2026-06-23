#kwargs (**)
'''def details(**a):
    print(a)
    print(type(a))
details()
d={"idnos":[10,20,30],
   "names":["madhu","bharth","abraham"],
   "status":["p","a","p"]}
details(**d)'''

'''def details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
details()'''

#both * and ** usage
'''def final(*a,**b):
    d=2
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+1
        print(d)
    for i,j in b.items():
         print("key is",i)
         print("values is",j)
final()
d=[2,3,4,5,6,3,4]
final(*d)
e={"idnos":[10,20,30],
   "names":["madhu","bharth","abraham"],
   "status":["p","a","p"]}
final(**e)
final(*d,**e)'''


#max(),min(),sum()
'''print(max(3,6,8,9,10,11,20))

print(min(3,6,8,9,10,11,20))

print(sum(3,6,8,9,10,11,20))'''


#print(sum(5,6))
'''a=3,4,5,6,7,8,9
print(sum(a))'''

#marks analysis report
'''students=int(input("enter the students"))
marks=[]
for i in range(i,students+1):
    marks=int(input(f"enter the student {i} marks"))
    b=marks.append(mark)
for i in marks:
    print(i)
print("Marks Analysis Report.........")
print("total students",students)
print("heighest marks",max(marks))
print("lowest marks",min(marks))
print("average is",sum(marks)/students)'''


#global and local variables
#first case ofb global variable
'''a=3
def check():
    print("inside the value is",a)
check()
print("outside value is",a)'''

#second case ofb global variable
'''a=2
def check():
    a=5
    a=a**2
    print("inside the value is",a)
check()
print("outside value is",a)'''


#third case both global and local variables
'''a=4
b=9
def check2():
    a=3
    print("inside value is",a)
    a=10
    print("updated value is",a)
    b=12#local variable
    b=b+a
    print("value of b is",b)
check2()
print("a value is",a)
print("b value is",b)'''

#final case both global and local variables
'''a=4
def final():
    global a,b
    print("inside value is",a)
    a=5
    print("updated value is",a)
    #global b
    b=13
    b=b+a
    print("b value is",a)
final()
print("value of a is",a)
print("value of b is",b)'''

    





