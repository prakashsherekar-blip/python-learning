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