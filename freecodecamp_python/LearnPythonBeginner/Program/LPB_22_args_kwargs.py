# Python *args and **kwargs
# In Python, *args and **kwargs allow you to pass a variable number of arguments to a function.

# In simple words:
# - *args → Accepts multiple positional arguments.
# - **kwargs → Accepts multiple keyword arguments.
# These concepts are important when working with Python functions, decorators, APIs, and frameworks.


# 1. Understanding *args
# Suppose you want to create a function that accepts multiple numbers and calculates their sum.

# *Without args:

def addition(a, b):
    return a + b

print(addition(10, 20))
# What if you want to pass 3, 4, or 10 numbers? You would need to change the function.

# *Using args:
def addition(*args):
    print(args)

addition(10,20,30,40,50)
# Notice that Python collects all positional arguments into a tuple.

# Example: Calculate the sum
def addition(*args):
    total = 0

    for num in args:
        total += num

    return total

print(addition(10, 20))
print(addition(10, 20, 30))
print(addition(10, 20, 30, 40))

# Remember: args is just a variable name. The * is what makes it collect positional arguments.

# 2. Understanding **kwargs
# **kwargs allows you to pass multiple keyword arguments (key-value pairs).

def employee_details(**kwargs):
    print(kwargs)

employee_details(
    name="Prakash",
    age=33,
    designation="Data Engineer",
    experience=10
)
# Notice that Python collects keyword arguments into a dictionary.

# Example: Access dictionary values

def employee_details(**kwargs):

    for key, value in kwargs.items():
        print(key, ":", value)

employee_details(
    name="Prakash",
    skill="Snowflake",
    experience=10
)

# 3. Difference between *args and **kwargs
# Feature	*args	**kwargs
# Accepts	Positional arguments	Keyword arguments
# Data type	Tuple	Dictionary
# Representation	*	**
# Access	Loop through values	Loop through key-value pairs
# Example	10, 20, 30	"name=""Prakash"""

def demo(*args, **kwargs):
    print("Args:", args)
    print("Kwargs:", kwargs)

demo(10, 20, 30, name="Prakash", skill="Snowflake")

# 4. Using *args and **kwargs together

def employee_details(*args, **kwargs):

    print("Positional arguments:")

    for value in args:
        print(value)

    print("Keyword arguments:")

    for key, value in kwargs.items():
        print(key, ":", value)


employee_details(
    "Prakash",
    "Data Engineer",
    experience=10,
    skill="Snowflake"
)


# 5. Practical Data Engineering example
# Imagine you are building a reusable function to process API records. Different APIs may send different parameters.

def process_data(source, *tables, **config):

    print("Source:", source)

    print("Tables to process:")
    for table in tables:
        print(table)

    print("Configuration:")
    for key, value in config.items():
        print(key, ":", value)


process_data(
    "Snowflake",
    "CUSTOMERS",
    "ORDERS",
    "PRODUCTS",
    database="SALES_DB",
    schema="PUBLIC",
    warehouse="COMPUTE_WH"
)

# Here:
# - source accepts one regular argument.
# - *tables accepts multiple table names.
# - **config accepts multiple configuration parameters.
# This is useful when designing reusable Python functions for ETL pipelines.


# 6. Important: Unpacking with * and **
# Example A: Unpacking a list
def addition(a, b, c):
    return a + b + c

numbers = [10, 20, 30]

print(addition(*numbers))

# Here, *numbers unpacks the list into three positional arguments.

# Example B: Unpacking a dictionary

def employee(name, skill, experience):
    print(name, skill, experience)

details = {
    "name": "Prakash",
    "skill": "Snowflake",
    "experience": 10
}

employee(**details)
# Here, **details unpacks dictionary keys as keyword argument names and values as their corresponding arguments.

# Remember this distinction
# * List / Tuple :  Unpacks positional values
# ** Dictionary : Unpacks keyword arguments

