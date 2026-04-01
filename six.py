import pandas as pd
x=int(input("enter tha size of dic"))

d={}

for i in range(0,x):
    s=[]
    a=eval(input("enter tha key"))
    n=eval(input("enter tha size of key element"))
    for j in range(0,n):
        r=eval(input("enter tha value"))
        s.append(r)
    d.setdefault(a,s)
    
df=pd.DataFrame(d)
df.to_csv("d:/documents.csv")