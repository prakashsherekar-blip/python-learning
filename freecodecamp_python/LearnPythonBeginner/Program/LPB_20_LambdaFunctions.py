# A Lambda Function is a small, anonymous function in Python that can be written in a single line without using the def keyword.

# In simple words, when you need a small function for a quick operation, you can use a Lambda function.

# 1. Normal function vs Lambda function

# Traditional function using def:

def square(num):
    return num * num

print(square(5))

# Same operation using Lambda:

square = lambda num: num * num

print(square(5))

# 2. Lambda function syntax : lambda arguments : expression

# - lambda – Keyword used to create a Lambda function.
# - arguments – Input parameters.
# - : – Separates parameters and expression.
# - expression – Operation that returns the result.


# 3. Lambda with multiple arguments

addition = lambda a, b: a + b
print(addition(10, 20))

multiply = lambda a, b: a * b
print(multiply(5, 4))

# 4. Lambda with if-else
check_number = lambda num: "Even" if num % 2 == 0 else "Odd"
print(check_number(10))
print(check_number(7))

# 5. Lambda with map()
# This is an important concept for Data Engineering.
# The map() function applies a given function to every element in an iterable.
# Example: Convert numbers into squares.

numbers = [1, 2, 3, 4, 5]
result = map(lambda x: x ** 2, numbers)
print(list(result))

# 6. Lambda with filter()
# The filter() function selects elements based on a condition.

numbers = [1, 2, 3, 4, 5, 6, 7, 8]
result = filter(lambda x: x % 2 == 0, numbers)
print(list(result))

# Explanation:
# - lambda x: x % 2 == 0 checks whether a number is even.
# - filter() keeps only elements where the condition is true.

# 7. Lambda with sorted()
# Imagine you have employee records and want to sort employees based on salary.

employees = [
    {"name": "Prakash", "salary": 50000},
    {"name": "Rahul", "salary": 30000},
    {"name": "Sneha", "salary": 70000}
]

result = sorted(employees, key=lambda x: x["salary"])

print(result)

# For descending order:

result = sorted(
    employees,
    key=lambda x: x["salary"],
    reverse=True
)

# 8. Difference between map(), filter() and lambda
# Function	Purpose	Example
# lambda	Creates an anonymous function	lambda x: x*2
# map()	Transforms every element	Square numbers
# filter()	Filters elements based on condition	Select even numbers
# sorted()	Sorts elements	Sort employees by salary

numbers = [1, 2, 3, 4, 5]

print('numbers: ', numbers)
# Transform
numbers_map = list(map(lambda x: x*2, numbers))
print('Transform with Lambda Function: ', numbers_map)

# Filter
numbers_filter = list(filter(lambda x: x>2, numbers))
print('Filter with Lambda Function: ', numbers_filter)

# Sort
numbers_sort = sorted(numbers, key=lambda x: -x)
print('Sort with Lambda Function: ',numbers_sort)


# 9. Practical Data Engineering example
# Imagine you receive transaction data from a REST API.
# You want to extract transactions greater than ₹2,000 and apply a 10% discount.

transactions = [
    {"id": 101, "amount": 1000},
    {"id": 102, "amount": 3000},
    {"id": 103, "amount": 5000},
    {"id": 104, "amount": 1500}
]

# Filter high-value transactions
high_value = list(
    filter(lambda x: x["amount"] > 2000, transactions)
)

# Apply 10% discount
discounted = list(
    map(
        lambda x: {
            **x,
            "discounted_amount": x["amount"] * 0.9
        },
        high_value
    )
)

print(discounted)