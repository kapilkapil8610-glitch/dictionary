x=int(input("enter tha size of dic"))

d={}

for i in range(0,x):
    a=eval(input("enter tha key"))
    v=eval(input("enter tha value"))
    d.setdefault(a,v)
print(d)

