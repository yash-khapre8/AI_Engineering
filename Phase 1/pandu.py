import pandas as pd

data ={
   "name": ["yash", "rahul","vivek","virat"],
   "Age": [20, 21, 22,55],
   "City": ["Mumbai", "Pune", "Delhi", "HYD"]
}

d = pd.DataFrame(data)
# print(d)
# print(d.info())
print(d.shape)
print(d.columns)