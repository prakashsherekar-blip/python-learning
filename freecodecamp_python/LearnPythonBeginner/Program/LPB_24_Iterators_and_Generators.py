# Python Iterators and Generators
# Iterators and generators are important Python concepts, especially in Data Engineering, where we process large datasets, API responses, CSV files, and database records efficiently.

# Let's understand them step by step.
# 1. What is an Iterable?
# An iterable is any Python object that you can loop through using a for loop.

# Examples:
# - List
# - Tuple
# - String
# - Dictionary
# - Set

numbers = [10, 20, 30, 40]

for num in numbers:
    print(num)

# A list is iterable because Python can retrieve its elements one by one.

# 2. What is an Iterator?
# An iterator is an object that remembers its current position and returns the next value whenever you call next().

# Python provides two important functions:
# - iter() – converts an iterable into an iterator.
# - next() – retrieves the next item from an iterator.
# Example:

numbers = [10, 20, 30, 40]

my_iterator = iter(numbers)

print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
print(next(my_iterator))
# print(next(my_iterator)) # StopIteration This exception means there are no more elements to retrieve.

# Iterable vs Iterator
# Iterable	Iterator
# Can be looped through	Returns values one at a time
# Example: list, tuple	Example: iter(list)
# Does not necessarily track iteration position	Maintains current position
# Supports iter()	Supports next()


# 4. What is a Generator?
# A generator is a simpler way to create an iterator.

# Instead of implementing __iter__() and __next__() manually, we use the yield keyword.

# Example:

def my_generator():

    yield 10
    yield 20
    yield 30
    yield 40


result = my_generator()

print(next(result))
print(next(result))
print(next(result))

# Notice that calling the generator function does not execute all its statements immediately. It returns a generator object.

# Each next() call resumes execution until the next yield.

# 5. Iterator vs Generator
# Feature	Iterator	Generator
# Creation	Class or iterator object	Function with yield
# Methods	__iter__(), __next__()	Automatically provided
# Code	Usually more code	Less code
# Memory	Depends on implementation	Produces values lazily
# Use case	Custom iteration logic	Efficient sequential processing
 
 # Important: Every generator is an iterator, but not every iterator is a generator.

#  6. Practical Data Engineering Example
# Imagine an API returns 1 million transaction records.

# If you create a complete transformed list, you may consume significant memory.

# Instead, you can process records one at a time using a generator.

transactions = [
    {"id": 101, "amount": 500},
    {"id": 102, "amount": 1500},
    {"id": 103, "amount": 2000},
    {"id": 104, "amount": 300}
]


def process_transactions(records):

    for record in records:

        if record["amount"] >= 1000:

            yield {
                "transaction_id": record["id"],
                "amount": record["amount"],
                "status": "HIGH_VALUE"
            }


result = process_transactions(transactions)

for transaction in result:
    print(transaction)