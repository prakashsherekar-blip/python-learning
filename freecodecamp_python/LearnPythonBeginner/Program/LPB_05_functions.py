
# # ------------- Function --------------------

# def sayhi(name):
#     print("Hello there",name)

# sayhi("prakash")


# # ---------------- Return Statement --------------

# # cube program

# def cube(num):
#     print('Number :', num)
#     return num * num * num 

# result = cube(99)
# print('Cube of Number :',result)


# # -------------- Decorators ----------------

# print('\nFunction with Decorators\n')

# def my_decorator(func):

#     def wrapper(num):
#         # Operation 1: Log Function name
#         print("Function Name:", func.__name__)

#         # Operation 2: Log input
#         print("Input Number:", num)

#         # Operation 3: Valid input 
#         if num <= 0:
#             print("Invalid number, please go with positive number!")
#             return None

#         # Operation 4: Execute Original Fuctions
#         result = func(num)

#         # Operation 5: Log output
#         print("Square Output: ", result)

#         # Operation 6: Additional calculation for Cube
#         print("Additional Calculation for Cube! \nCube Output: ", num * num * num)

#         return result
#     return wrapper

# @my_decorator
# def square(num): 
#     return num * num


# result = square(2)
# #--------------------------

#-------- Function for string operations

from functools import wraps
import time

def my_decorators_string(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

         # 1. Start time
        start_time = time.perf_counter()
        # name = args[0]
        # age = args[1]
        # gender = args[2]
        name, age, gender = args # chatgpt suggestions 
        #1. Operation 1: Functions name
        print('Functions name', func.__name__)

        #2 Operation 2: Get the value
        print(f"name :{name}")
        print(f"Age : {age}")
        print(f"Gender : {gender}")

        print("Perfrom String operations on Name variable")

        #3 Operation 3: Valid Input
        # if name.isalpha(False):
        #     print("Input is Invalid")

        #4 Operation 4: Length of String 
        print(f"Length of {name} :", len(name))

        #5 Operations 5: Upper case and Lower case 
        print(f"Upper case {name} :", name.upper())
        print(f"Lower case {name} :", name.lower())


        # Operation 6: Split string 
        # first_name = name.split(" ")[0]
        # print(f"Extract First Name from {name } :", first_name)

        # Scenario 1
        # print("\nScenario 1: Decrease character from string one by one\n") 
        # for i in range(len(first_name), 0, -1):
        #     print(first_name[:i])

        # # Scenario 2
        # print("\nScenario 2: Increase character from string one by one\n") 
        # for i in range(1, len(first_name) +1):
        #     print(first_name[:i])

        # # Scenario 3 
        # print("\nScenario 3: Remove character from string one by one\n") 
        # for i in range(len(first_name)):
        #     print(" "* i + first_name[i:])

        # # Scenario 3 
        # print("\nScenario 4:\n") 
        # for i in range(len(first_name)-1, -1,-1):
        #     print(' ' * i + first_name[i:])

        result = func(*args, **kwargs)
        print(f"Reverse String {name}", result)


        # 3. End time
        end_time = time.perf_counter()

        # 4. Calculate execution time
        execution_time = end_time - start_time

        #print("Function Name: ", strhandling.__name__)
        print(f"Execution Time: {execution_time:.6f} seconds")
        #print("Document Name: ", strhandling.__doc__)

        return result 
    return wrapper 



@my_decorators_string
def strhandling(name, age, gender):
    """This function reverses a string."""

    return name[::-1]

# strhandling("Prakash Sherekar")

names = [('Prakash Sherkear',32, "M"), ('Ruhansh Sherekar', 1, "M"), ('Sneha Sherekar', 28, "F")]

for name, age, gender in names:
    strhandling(name, age, gender)
    print("-------------------")
    


