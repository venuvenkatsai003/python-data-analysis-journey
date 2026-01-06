#logical operators are used to combine conditional statements
#python has 3 logical operators: and, or, not

#and
a=20
b=30
c=50

if a>b and a>c:
    print("a is the greatest")
elif b>a and b>c:
    print("b is the greatest")
else:
    print("c is the greatest")

#or
a=20
b=30
c=50
if a>b or a>c:
    print("a is the greatest")

#not
a=20
b=30
if not a>b:
    print("a is not greater than b")