import pandas as pd
import random

# LOAD A CSV FILE
df = pd.read_csv('practice_customer_data.csv')


# View the top and bottom rows
# print(df.head())
# print(df.tail())

# View columns
# print(df.columns)


# Check dimensions, column names, and data types
# print(f"Data Shape: {df.shape}")
# print(f"Columns: {df.columns}")
# print(f"Data types: {df.info()}")

# SELECT a single column
ages = df['age']
# print(ages)

# select multiple columns
cols = df[['customer_id', 'city', 'total_spend']]
# print(cols)

# First three cities
first_three_cities = df.loc[0:2, ["customer_id", "city"]]
# print(first_three_cities)

print("**************************************************************")

num = random.randint(1, 10)

data = {
    'Name': ['Ali', 'Sara', 'Bilal', 'Zoya'],
    'Age': num,
    'City': ['Lahore', 'Islamabad', 'Karachi', 'peshawar'],
    'Salary': [700000, 80000, 110000, 90000]
}

df = pd.DataFrame(data, index=['emp1', 'emp2', 'emp3', 'emp4'])

# Selecting a Column
# print(df['Name'])
# print(df[['Name', 'Age']])
# print(df.head())
print("*****************")


# Slicing Rows: Passing a slice (start:stop) selects rows, not columns.
# print(df[0:3])

# LABEL BASED INDEXING
# .loc selects data strictly by index names and column names. Its syntax is always df.loc[row_selection, column_selection].
# print(f"{df.head()} \n")
# print(df.loc['emp3', 'Salary'])


# print(df.loc['emp2', 'Name'])
# print(df.loc['emp1': 'emp2', 'Name': 'Salary'])


# print(df.iloc[0:3])
# print(df.iloc[1:3])

# print(df.head())
# print(df.loc['emp1', 'City'])

# print(df.loc[['emp1', 'emp2'], ['Name', 'Age']])

# MINI PANDAS PROJECT

df = pd.read_csv('practice_customer_data.csv')

# Finding Duplicates
duplicates = df.duplicated().sum()
print(f"Number of duplicates: {duplicates}")

# Removing Duplicates
df = df.drop_duplicates()

# Checking duplicates after droping all
print(f"After dropping duplicates: {df.duplicated().sum()}")

# Handle missing values
print(df.isnull().sum())
df['age'] = df['age'].fillna(df['age'].median())
df['category'] = df['category'].fillna('unknown')
print(df.isnull().sum())















