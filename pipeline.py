import sys
import pandas as pd
print("arguments:", sys.argv)
print("Hello from pipeline.py")
df=pd.DataFrame    ({'a': [1, 2], 'b': [3, 4]})
print()
month = sys.argv[1]
year = sys.argv[2]
df.to_parquet(f'./output/pipeline_output_{month}_{year}.parquet')
print(f'This is a test pipeline script.,month={month}')
print(f'This is a test pipeline script.,year={year}')
print("Dataframe:")

