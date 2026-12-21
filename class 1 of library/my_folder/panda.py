import pandas as pd
""" df=pd.read_csv('20.csv',encoding='utf-8')
print(df)  """
data={
  'name':['Utsav','Sampada','Sandhyda'],
  'age':[1,2,3],
  'cl':[3,2,1]
}
df=pd.DataFrame(data)
print(df)
print(df.head(2))
print(df.tail(1))
print(df.info())
