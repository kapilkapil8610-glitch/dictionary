

import pandas as pd
d={'id':[33,44,55],'name':['ravi','sonu','sachin',],'age':[44,33,22],'city':['deli','noida','rampur']}
df=pd.DataFrame(d)
print(df)

df.to_csv("d:/kapil111.csv")