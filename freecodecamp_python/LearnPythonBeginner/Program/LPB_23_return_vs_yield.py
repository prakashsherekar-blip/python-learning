# Python return vs yield
# Both return and yield are used to produce values from a Python function, but they work differently.

# The simplest way to remember:
# - return → Returns a result and terminates the function.
# - yield → Produces a value and pauses the function, allowing it to continue later.
# Let's understand with examples.

# 1. Understanding return
# The return statement sends a result back to the caller and exits the function.

def get_numbers():
    return 10
    return 20
    return 30

result = get_numbers()

print(result)

# Why only 10?

# Because once Python executes return 10, the function terminates. The remaining statements are never executed.



# 2. Understanding yield
# The yield statement produces a value and pauses the function's execution.

# When you request the next value, the function resumes from where it paused.

def get_numbers():
    yield 10
    yield 20
    yield 30

result = get_numbers()

print(result)

# Why?

# Because yield creates a Generator object instead of directly returning a value.

# To see the actual values, use a loop:

for num in get_numbers():
    print(num)


# You can also manually retrieve values using next():

def get_numbers():
    yield 10
    yield 20
    yield 30

result = get_numbers()

print(next(result))
print(next(result))
print(next(result))
# print(next(result)) # A fourth next(result) raises StopIteration because the generator has finished.


# 4. Difference between return and yield
# Feature	return	yield
# Purpose	Returns a result	Produces values one at a time
# Execution	Terminates function	Pauses function
# Output	Value	Generator object
# Memory	May require storing a complete result	Can generate values on demand
# Multiple values	Can return a list/tuple	Can yield values individually
# Resume execution	No	Yes