import pandas as pd 
from sqlalchemy import create_engine 

df = pd.read_csv('movie_comments.csv')
print(df.shape, df.columns.tolist())

df = df.reset_index(names='id')
engine = create_engine('postgresql+psycopg2://ml:ml_pass@localhost:5432/mlproject')
df.to_sql('comments', engine, if_exists='replace', index=False)
print('loaded')