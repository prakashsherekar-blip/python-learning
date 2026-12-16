
# monthsConversions = {
#     'jan': 'January',
#     'feb': 'February',
#     'mar': 'March',
#     'apr': 'April',
#     'may': 'May',
#     'jun': 'June',
#     'jul': 'July',
#     'aug': 'August',
#     'sep': 'September',
#     'oct': 'October',
#     'nov': 'November',
#     'dec': 'December'
# }

# # print(monthsConversions['jan']) # method 1 

# # print(monthsConversions.get(('MAR').lower(), 'Not a valid key'))

# # result = [monthsConversions.get(month,'Invalid')
# #       for month in ['jan', 'feb','nov','jul','dec']]
# # print(result)

# # months = ['jan', 'feb','nov','jul','dec']
# # for month in months: 
# #     print(month)


# # print(monthsConversions.get(month,'Invalid')) # Get value using key and if not found we use default
# # print(monthsConversions.keys()) # Return all keys 
# # print(monthsConversions.values()) # Return all values
# # print(monthsConversions.items()) # Return key-value pairs
# # monthsConversions.update({'nov' : 'prakash'}) # Add or update values
# # print(monthsConversions.get('nov')) 
# # monthsConversions.update({'sun' : 'Sunday'}) # Newly add key 'sun'
# # print(monthsConversions.get('sun')) 
# # monthsConversions.pop('sun') # Remove specified key
# # print(monthsConversions.items())
# # monthsConversions.popitem() # Remove last inserted item
# # print(monthsConversions.items())
# # new_monthsConversions = monthsConversions.copy() # Create shallow copy
# # print(new_monthsConversions)
# # new_monthsConversions.clear() # Remove all elements
# # print(new_monthsConversions)
# # monthsConversions.setdefault('city', 'Pune')
# # print(monthsConversions.items())

# months = ['jan', 'feb', 'mar', 'apr']

# result = dict.fromkeys(months, 0)

# print(result)


# Dictionary Comprehension is a short and clean way to create a dictionary using a single line of code.

# Just like List Comprehension, instead of writing multiple lines using a for loop, we can create a dictionary in one line.

# Dictionary Comprehension is a short and clean way to create a dictionary using a single line of code.
# Just like List Comprehension, instead of writing multiple lines using a for loop, we can create a dictionary in one line.

squares = {}

for num in range(1, 6):
    squares[num] = num ** 2

print(squares)

# 2. Using Dictionary Comprehension
# The same code can be written in one line:

squares = {num: num ** 2 for num in range(1, 6)}

print(squares)

# ''new_dict = {key: value for item in iterable}

# Understand each part:
# Part	Meaning
# key	Dictionary key
# value	Dictionary value
# item	Variable representing each element
# iterable	List, tuple, range, etc.

# 3. Dictionary Comprehension with conditions (if)

even_squares = {
    num: num ** 2
    for num in range(1, 11)
    if num % 2 == 0
}

print(even_squares)

# 4. Dictionary Comprehension using two lists

employees = ["Prakash", "Rahul", "Sneha"]
salaries = [50000, 60000, 70000]

employee_salary = {
    name: salary
    for name, salary in zip(employees, salaries) # Important: zip() combines corresponding elements from two iterables.
}

print(employee_salary)

# 5. Dictionary Comprehension with if-else

employees = {
    "Prakash": 50000,
    "Rahul": 30000,
    "Sneha": 70000
}

salary_status = {
    name: "High Salary" if salary >= 50000 else "Low Salary"
    for name, salary in employees.items()
}

print(salary_status)

# Notice the difference:
# - if at the end → filters dictionary entries.
# - if-else before the for → determines the value.

transactions = [
    {"id": 101, "amount": 1000},
    {"id": 102, "amount": 2500},
    {"id": 103, "amount": 500}
]

transaction_dict = {
    record["id"]: record["amount"]
    for record in transactions
}

print(transaction_dict)