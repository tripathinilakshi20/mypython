print("enter the number")
a=float(input("enter the 1st number"))
b=float(input("enter the 2nd number"))
print("ente rthe operator")
print("+ for adittion/n-for subtration/n* for multiplication/n\ for division")
op=int(input("enter the operationr"))
if op==1:
    c=a+b
    print(c)
elif op==2:
    c=a-b
    print(c)
elif op==3:
    c=a*b
    print(c)    
elif op==4:
    c=a/b
    print(c)
else:
    print("chose corret operation")

