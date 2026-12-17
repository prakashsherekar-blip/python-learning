# Python sorted(), key, and reverse
# Python provides the sorted() function to sort data in ascending or descending order.

# It is very useful when working with:
# - Employee records and salaries.
# - Transaction amounts.
# - API response data.
# - Customer information.
# - Data Engineering transformations.
# Let's understand each concept with examples.


# 1. sorted() – Sort a collection
# Syntax : sorted(iterable, key=None, reverse=False)

# Parameter	Meaning
# iterable	List, tuple, string, dictionary, etc.
# key	Defines the sorting criteria
# reverse	True for descending, False for ascending

numbers = [50, 10, 40, 20, 30]

result = sorted(numbers)

print(result)

# By default, sorted() sorts in ascending order.

# Sorting in descending order

numbers = [50, 10, 40, 20, 30]

result = sorted(numbers, reverse=True)

print(result)


# Remember:
# - reverse=False → Ascending.
# - reverse=True → Descending.

 # 2. Difference between sorted() and sort()

numbers = [50, 10, 40, 20]

result = sorted(numbers)

print(result)
print(numbers)

# sorted() returns a new sorted list. It does not modify the original list.

# Using sort()

numbers = [50, 10, 40, 20]

numbers.sort()

print(numbers)


# 3. key – Sort based on a specific condition
employees = ["Rahul", "Amit", "Neha", "Christopher"]

result = sorted(employees)

print(result)

# By default, strings are sorted alphabetically.

# But what if you want to sort employees based on the length of their names?

# Use key=len.

employees = ["Rahul", "Amit", "Neha", "Christopher"]

result = sorted(employees, key=len)

print(result)

#output: ['Amit', 'Neha', 'Rahul', 'Christopher']
# When two values have the same sorting key, their original relative order is preserved. This is called stable sorting.


# 4. Using lambda with key

# You can use a lambda function to define custom sorting logic.

employees = [
    {"name": "Rahul", "salary": 50000},
    {"name": "Amit", "salary": 70000},
    {"name": "Neha", "salary": 60000}
]

result = sorted(
    employees,
    key=lambda employee: employee["salary"],
    reverse=True

)

for employee in result:
    print(employee)


# 5. Sorting by multiple columns
# Imagine you have employee records and want to sort by department first and salary second.

employees = [
    {"name": "Rahul", "department": "IT", "salary": 50000},
    {"name": "Amit", "department": "HR", "salary": 60000},
    {"name": "Neha", "department": "IT", "salary": 70000},
    {"name": "Priya", "department": "HR", "salary": 45000}
]

result = sorted(
    employees,
    key=lambda emp: (emp["department"], emp["salary"])
)

for emp in result:
    print(emp)


# Different sorting directions for multiple columns
# Suppose you want:
# - Department ascending.
# - Salary descending.
# You can use a negative salary for numeric values:

# result = sorted(
#     employees,
#     key=lambda emp: (emp["department"], -emp["salary"])
# )


# 6. Practical Data Engineering example
# Imagine you receive transaction records from an API.

# You want to identify the highest-value transactions first.

transactions = [
    {"transaction_id": 101, "amount": 500},
    {"transaction_id": 102, "amount": 2500},
    {"transaction_id": 103, "amount": 1500},
    {"transaction_id": 104, "amount": 4000}
]

sorted_transactions = sorted(
    transactions,
    key=lambda transaction: transaction["amount"],
    reverse=True
)

for transaction in sorted_transactions:
    print(transaction)


# 7. sorted() with itemgetter()

# Python also provides itemgetter() from the operator module.

# Instead of writing:

key=lambda emp: emp["salary"]

# You can write:


from operator import itemgetter

result = sorted(employees, key=itemgetter("salary"))

print(result)


# For multiple dictionary keys:

result = sorted(
    employees,
    key=itemgetter("department", "salary")
)

# Both approaches are useful. For beginners, start with lambda because it makes the sorting logic explicit.