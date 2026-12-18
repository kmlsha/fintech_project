# using pandas viewing and manipulating dataframes

import pandas as pd

df = pd.read_sql_table('fintech_savings_dormancy', con='mysql+pymysql://root:@localhost/fintech')

# print(df.isnull().sum())  # prints the count of null values for each column

# print(df.duplicated().sum())

# unique_values = df['app_plan'].unique()

# print(unique_values)  # prints the unique values in the 'app_plan' column

print(df["churn_90d"].value_counts())