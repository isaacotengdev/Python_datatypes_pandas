import pandas as pd


# Numeric Types --- 
# INT === Whole numbers, no decimal. Unlimited size in Python 3. 
# FLOAT === Decimal numbers, for precision in calculations.

age = 34 #int
height = 10.7 #float

print(type(age), type(height))

'''
Data Engineering Insight
int and float map to SQL types (INTEGER, FLOAT)
Large-scale pipelines need correct numeric casting
'''

#Boolean
is_active = False

if is_active:
    print("Is active")
else:
    print('Not active')
print(type(is_active))

'''
Feature flags
Filtering conditions
Data validation logic
'''

# Strings : Text Data 
# Sequences of characters, immutable[refers to objects that cannot be modified after creation,]. 
# Great for handling file paths, logs, or text data in ETL.

name = 'Data Engineer'
# print(name[0])

#for n in name:
   # print(n)

# Concatenation
role = "Python  {}".format(name)
#print(role)

#Splitting and joining (useful for CSV parsing)
csv_line = "id,name,age,Alice,30"
fields = csv_line.split(',')
#print(fields)

cleaned = [ field.strip() for field in fields]
output = '-'.join(cleaned)
#print(output)


'''
Raw CSV data is usually loaded as strings
Must convert to correct types
'''

# Collection Types (Critical for ETL)
# List == Mutable, ordered collections. Ideal for dynamic data like query results.
numbers = [4,5,6,7,1]
numbers.append(56)
print(numbers)
numbers.sort()
'''
Row storage
Iteration batches
'''

# Tuples (tuple): Immutable lists. Use for fixed data, like coordinates or config values.

coordinates = (40.7128, -74.0060)
print(coordinates[0])
'''
Data should not change
Representing fixed schema structures
'''

# Dictionaries (dict): Key-value pairs,Perfect for JSON-like data in APIs or configs.

user_profile = {
    "name": "Bob",
    "age": 28,
    "skills": ["Python", "SQL", "Pandas"]
}

user_profile['experience'] = '15 years'
print(user_profile)


for k in user_profile.keys():
    print(f" {k}")

'''
JSON
API responses
Configuration files
Schema mapping
'''
# Set (Unique Values) -- Unordered, unique items. Great for deduplication in data cleaning.

log_entries = ["error1", "error2", "error1", "warning"]
print(log_entries)

unique_logs = set(log_entries)

print(unique_logs)

new_logs = {"error3", "warning"}
combined = new_logs.union(unique_logs)
print(combined)
'''
Deduplication logic
Validation
'''

# Key Takeaway: Choose types based on mutability, order, and uniqueness needs. 
# In data engineering, lists and dicts are your workhorses for ETL.


# Pandas Pandas uses Series (1D arrays Series (column)) and DataFrames (2D tables (DataFrame (table)), built on NumPy arrays but with labels.
# high-performance data manipulation library built on NumPy

data = [7,5,6,7,7,9]
#print(type(data))
my_series = pd.Series(data)
#print(type(my_series))

df = pd.read_csv('data.csv') # Handle large files with chunksize=1000 for memory efficiency.
print(type(df))
#print(df)

# 2.2 Transform: Cleaning and Manipulating
# Use Python data types under the hood—e.g., apply functions to columns (Series are like enhanced lists).

# Handle missing data (NaN is float, but we can fill)
df['age'] = df["age"].fillna(df["age"].mean())
df['salary'] = df["salary"].fillna(0)

#print(df)
# Filter rows (like list comprehension)
high_salary = df[df["salary"] > 60000]
print(high_salary)

# Group and aggregate (dict-like)
avg_salary_by_age = df.groupby('age')['salary'].mean()
print(avg_salary_by_age)

# Apply custom function (strings and numerics)
def categorize_age(age):
    return "Young" if age < 30 else "Experienced"

df['category'] = df['age'].apply(categorize_age)
print(df)
# Output: (full DataFrame with new column)

# Load to new CSV
df.to_csv('cleaned_data.csv', index=False)

# Or to JSON (dict-like)
df.to_json('cleaned_data.json', orient='records')
print("Data loaded successfully!")

import matplotlib.pyplot as plt 


age_counts = df['age'].value_counts().sort_index()

plt.figure(figsize=(7, 7))
plt.pie(age_counts, labels=age_counts.index.astype(int), 
        autopct='%1.0f%%', startangle=90, colors=plt.cm.Pastel1(range(len(age_counts))))
plt.title('Employee Count by Age', fontsize=14)
plt.axis('equal')
plt.show()