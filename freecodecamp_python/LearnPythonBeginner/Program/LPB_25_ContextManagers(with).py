# Python Context Managers (with statement)
# A Context Manager in Python is used to manage resources automatically.

# For example:
# - Opening and closing files.
# - Connecting and disconnecting from databases.
# - Managing network connections.
# - Handling locks in multithreading.
# The most common example is the with statement.

# 1. Why do we need Context Managers?
# Imagine you open a file using Python.


file = open("employees.txt", "r")

content = file.read()

print(content)

file.close()

# Here, we manually close the file using file.close().

# Problem: What happens if an error occurs before file.close()?

# The file might remain open.

# Python Context Managers solve this problem.

# 2. Using the with statement
# Let's rewrite the previous example:

with open("employees.txt", "r") as file:

    content = file.read()

    print(content)

# That's it!

# Python automatically closes the file after the with block finishes, even if an exception occurs.

# Best practice
#  Use with when working with files.

# 3. Reading and writing CSV files
# This is particularly useful in Data Engineering.

# Example: Reading a CSV file

import csv

with open("employees.csv", "r") as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row)


# Suppose employees.csv contains:

# id,name,salary
# 101,Rahul,50000
# 102,Amit,60000
# 103,Neha,70000

# Output:

# {'id': '101', 'name': 'Rahul', 'salary': '50000'}
# {'id': '102', 'name': 'Amit', 'salary': '60000'}
# {'id': '103', 'name': 'Neha', 'salary': '70000'}



# Example: Writing a CSV file

import csv

data = [
    ["101", "Rahul", "50000"],
    ["102", "Amit", "60000"]
]

with open("output.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["id", "name", "salary"])

    writer.writerows(data)

# Python automatically closes output.csv when the block finishes.



# 4. Context Managers with Exception Handling
# Consider this example:


try:

    with open("employees.txt", "r") as file:

        content = file.read()

        print(content)

except FileNotFoundError:

    print("File does not exist")

# If the file doesn't exist, Python raises FileNotFoundError, and the exception is handled.

# The context manager still handles resource cleanup when an exception occurs inside the block.


# 5. Creating your own Context Manager
# Python allows us to create custom context managers using a class.

# Two important methods:
# - __enter__() – executes when entering the with block.
# - __exit__() – executes when leaving the with block.


class MyContext:

    def __enter__(self):

        print("Starting the process")

        return self

    def __exit__(self, exc_type, exc_value, traceback):

        print("Closing the process")


with MyContext():

    print("Processing data")


# Output

# Starting the process
# Processing data
# Closing the process

# Notice that __exit__() executes automatically after the with block.


# 6. Context Manager using contextlib
# Python also provides a simpler way to create context managers using @contextmanager.

from contextlib import contextmanager

@contextmanager
def my_context():

    print("Starting process")

    yield

    print("Ending process")


with my_context():

    print("Processing data")

# op
# Starting process
# Processing data
# Ending process


# Here:
# - Code before yield executes when entering.
# - Code after yield executes when exiting.
# - yield separates setup and cleanup.
# For reliable cleanup, put cleanup logic inside a finally block:

from contextlib import contextmanager

@contextmanager
def my_context():

    print("Opening connection")

    try:
        yield
    finally:
        print("Closing connection")


with my_context():

    print("Executing SQL query")





# 7. Real-world Data Engineering example
# Imagine your ETL pipeline reads a source file, transforms records, and writes the output.


def etl_process():

    with open("source.txt", "r") as source:

        data = source.read()

    with open("target.txt", "w") as target:

        target.write(data.upper())

    print("ETL process completed")


etl_process()

# Here:
# 1. Open the source file.
# 2. Read the source data.
# 3. Automatically close the source file.
# 4. Open the target file.
# 5. Write transformed data.
# 6. Automatically close the target file.
# This makes resource management safer and cleaner.