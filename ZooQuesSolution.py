import pandas as pd

df=pd.read_csv('zoo.csv')

print('Total number of animals : ',df['animal'].count(),'\n')
print('No of animals :\n ',df['animal'])
print('\n Sum of ',sum(df['water_need']))
print('\n Smallest water need of animal ',min(df['water_need']))
print('\n Largest water need of animal ',max(df['water_need']))


mean=sum(df['water_need'])/df['animal'].count()
print('\n Mean of water need ',mean)
median=df['animal'].count()//2
print(' Median of water need ',df['water_need'][median-1])

