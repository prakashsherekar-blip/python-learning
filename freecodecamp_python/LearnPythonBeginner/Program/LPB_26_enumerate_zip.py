# Python enumerate() and zip()
# Both enumerate() and zip() are built-in Python functions that are very useful when working with lists, tuples, dictionaries, CSV files, and API data.

# Let's understand them with simple examples and Data Engineering use cases.

# 1. enumerate() – Get index and value together
# Suppose you have a list of employees:

employees = ["Rahul", "Amit", "Neha", "Priya"]

for employee in employees:
    print(employee)

# Output
    # Rahul
    # Amit
    # Neha
    # Priya

# But what if you also want the index (position) of each employee?

# You could use range() and len():

employees = ["Rahul", "Amit", "Neha", "Priya"]

for i in range(len(employees)):
    print(i, employees[i])


# Output 

# 0 Rahul
# 1 Amit
# 2 Neha
# 3 Priya

# There is a simpler way: enumerate().

# Syntax : enumerate(iterable, start=0)

# - iterable: List, tuple, string, etc.
# - start: Starting index (default is 0).

employees = ["Rahul", "Amit", "Neha", "Priya"]

for index, employee in enumerate(employees):
    print(index, employee)

# Output 
# 0 Rahul
# 1 Amit
# 2 Neha
# 3 Priya

# Start Indexing from 1 

employees = ["Rahul", "Amit", "Neha", "Priya"]

for index, employee in enumerate(employees, start=1):
    print(index, employee)

# Output 
# 1 Rahul
# 2 Amit
# 3 Neha
# 4 Priya

# Important: enumerate() returns an iterator that produces index-value pairs.

# You can also convert it into a list:

employees = ["Rahul", "Amit", "Neha"]

result_list = list(enumerate(employees))
result_dict = dict(enumerate(employees))


print(result_list)
print(result_dict)

# 2. Practical Data Engineering example using enumerate()

# Imagine you are processing records from an API and want to assign a row number.

transactions = [
    {"id": 101, "amount": 500},
    {"id": 102, "amount": 1500},
    {"id": 103, "amount": 2000}
]

for row_number, transaction in enumerate(transactions, start=1):

    print(
        row_number,
        transaction["id"],
        transaction["amount"]
    )


# output
# 1 101 500
# 2 102 1500
# 3 103 2000

# This is useful for:
# - Assigning row numbers during processing.
# - Logging which record failed.
# - Tracking records in API responses.
# - Debugging ETL pipelines.

# 3. zip() – Combine two or more iterables

# Suppose you have two lists:

employees = ["Rahul", "Amit", "Neha"]

salaries = [50000, 60000, 70000]

# You want to combine employee names with their salaries.

# One traditional approach:

for i in range(len(employees)):

    print(employees[i], salaries[i])


# But Python provides a simpler function: zip().\

# Syntax : zip(iterable1, iterable2, ...)

employees = ["Rahul", "Amit", "Neha"]

salaries = [50000, 60000, 70000]

result = zip(employees, salaries)

print(list(result))
print(dict(result))

# Using zip() in a for loop

employees = ["Rahul", "Amit", "Neha"]

salaries = [50000, 60000, 70000]

for employee, salary in zip(employees, salaries):

    print(employee, salary)


# Combining three lists

employees = ["Rahul", "Amit", "Neha"]

salaries = [50000, 60000, 70000]

departments = ["IT", "HR", "Finance"]

for employee, salary, department in zip(
    employees, salaries, departments
):
    print(employee, salary, department)


# 4. Important: What happens if list lengths are different?

employees = ["Rahul", "Amit", "Neha", "Priya"]

salaries = [50000, 60000, 70000]

result = list(zip(employees, salaries))

print(result)

# output 
# [
#     ('Rahul', 50000),
#     ('Amit', 60000),
#     ('Neha', 70000)
# ]

# By default, zip() stops when the shortest iterable is exhausted.

# If you want to include all elements, use zip_longest() from itertools.

from itertools import zip_longest

employees = ["Rahul", "Amit", "Neha", "Priya"]

salaries = [50000, 60000, 70000]

result = list(zip_longest(employees, salaries, fillvalue="N/A"))

print(result)


# 5. Practical Data Engineering example using zip()

# Imagine you receive column names and row values from an API.

columns = ["employee_id", "name", "salary"]

values = [101, "Rahul", 50000]

employee_record = dict(zip(columns, values))

print(employee_record)


# This is especially useful when converting API data into dictionaries.

# You can also create multiple records:

columns = ["employee_id", "name", "salary"]

rows = [
    [101, "Rahul", 50000],
    [102, "Amit", 60000],
    [103, "Neha", 70000]
]

employees = []

for row in rows:
    employees.append(dict(zip(columns, row)))

print(employees)

# 6. Difference between enumerate() and zip()
# Feature	enumerate()	zip()
# Purpose	Get index and value	Combine multiple iterables
# Input	One iterable	Two or more iterables
# Output	Index-value pairs	Tuples of corresponding values
# Default behavior	Starts at index 0	Stops at shortest iterable
# Common use	Row numbering	Combining columns