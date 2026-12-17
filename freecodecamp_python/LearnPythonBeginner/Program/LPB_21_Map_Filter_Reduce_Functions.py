# 1. map() – Transform every element
# The map() function applies a function to every element in an iterable (such as a list).

# Syntax: map(function, iterable)
# Example 1: Square each number, Using a traditional for loop:

numbers = [1, 2, 3, 4, 5]

squares = []

for num in numbers:
    squares.append(num ** 2)

print(squares)



numbers = [1, 2, 3, 4, 5]
squere  = list(map(lambda x: x**2, numbers))
print(squere)

names = ['prakash', 'ruhansh']
result = list(map(lambda x: x.upper(), names))
print(result)

# 2. filter() – Filter elements based on conditions
# The filter() function selects elements from an iterable based on a condition.

# Syntax : filter(function, iterable)

# Example 1: Extract even numbers
# Using a traditional for loop:

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

even_numbers = []

for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers)


# Using filter() and Lambda:

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = filter(lambda x: x % 2 == 0, numbers)

print(list(result))


# 3. reduce() – Reduce multiple elements into one result

# The reduce() function applies an operation cumulatively to elements and produces a single result.
# Unlike map() and filter(), reduce() is available through the functools module.

#-------------------------------------------#
# Syntax                                    #
#-------------------------------------------#
# from functools import reduce.             #
# reduce(function, iterable)                #
#-------------------------------------------#

# Example 1: Calculate the sum of all numbers
# Using a traditional for loop:

numbers = [10, 20, 30, 40, 50]

total = 0

for num in numbers:
    total = total + num

print(total)

# Using reduce() and Lambda:

from functools import reduce

numbers = [10, 20, 30, 40, 50]

result = reduce(lambda a, b: a + b, numbers)

print(result)
# How reduce() works internally
                # Input: [10, 20, 30, 40, 50]
                # Step 1
                # 10 + 20

                # 30
                # Step 2
                # 30 + 30

                # 60
                # Step 3
                # 60 + 40

                # 100
                # Step 4
                # 100 + 50


# Example 2: Find the maximum number

from functools import reduce

numbers = [10, 45, 20, 90, 35]

maximum = reduce(lambda a, b: a if a > b else b, numbers)

print(maximum)

# 5. Practical Data Engineering example
# Imagine you receive transaction records from a REST API.

# Your requirements:
# 1. Extract transactions.
# 2. Filter transactions greater than ₹2,000.
# 3. Apply a 10% discount.
# 4. Calculate the total discounted amount.

from functools import reduce

transactions = [
    {"id": 101, "amount": 1000},
    {"id": 102, "amount": 3000},
    {"id": 103, "amount": 5000},
    {"id": 104, "amount": 1500},
    {"id": 105, "amount": 4000}
]

# Step 1: Filter high-value transactions
filter_data = list(filter(lambda x: x["amount"] > 2000, transactions))
print('Filter transactions greater than ₹2,000: ', filter_data)

# Step 2: Apply 10% discount
discounted_data = list(
    map(
        lambda x: 
            {
                **x,
                "discounted_amount" : x["amount"] *0.90
            }, filter_data
        )
    )
print('Apply a 10% discount :', discounted_data)


# Step 3: Calculate total discounted amount
total_amount = reduce(
    lambda a, b: a + b["discounted_amount"],
    discounted_data,
    0
)

print(discounted_data)
print("Total Amount:", total_amount)