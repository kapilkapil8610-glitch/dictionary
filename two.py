import pandas as pd


d = {
    'id': [33, 44, 55, 456, 25, 45, 85, 76, 99, 56], 
    'name': ['ravi', 'sonu', 'sachin', 'kapil', 'hirdesh', 'deepak', 'shivam', 'ram', 'sheyam', 'prem'],
    'age': [44, 33, 22, 55, 66, 85, 66, 75, 30, 25],
    'contact':[9557366476, 5468794561, 7894563215, 8523697413, 789654789, 3214569875, 8976547895, 456987123, 4569871238, 852147963]
}
df = pd.DataFrame(d)
print(df)

df.to_csv("d:/ram111.csv")