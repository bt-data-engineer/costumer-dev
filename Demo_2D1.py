import pandas as pd
data={
'student':['Ram','Ravi','Hemu','Raji'],
'Marks':[520,480,523,560],
'Ranks':[3,4,2,1]
}

df=pd.DataFrame(data)
print(df)
print('-'*50)
df=pd.DataFrame(data, index=['student1','student2','student3','student4'],)
print('won index',df)
print('='*50)
print('dimension=',df.ndim)
print('Size of data=',df.size)
print('Shape of data=',df.shape)
print('index of data=',df.index)
print()
print(df.head())
print(df.head(2))
print(df.tail())
print(df.tail(2))







