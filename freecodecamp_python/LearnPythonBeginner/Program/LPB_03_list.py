
# List 
# Mutable 
# ordered 
# Duplicate 
# contain different data type 
# print('-------- LIST -----------')

# friends = ['one', 'two', 'three', 'four','five']

# print('First index : ', friends[0], '\nLast index : '+friends[-1])
# print(friends[1:3])

# print("Friends List: ", friends)
# friends.append(['six', 'seven']) # ['one', 'two', 'three', 'four', 'five', ['six', 'seven']]
# print("After Append Operation: ",friends)

# friends.extend(['six', 'seven'])
# print("After Extend Operations: ", friends)

# operation ='append'
# print("Friends List: ", friends)
# if operation == "append":
#     friends.append(['six', 'seven']) # ['one', 'two', 'three', 'four', 'five', ['six', 'seven']]
#     print("After Append Operation: ",friends)
# else:
#     friends.extend(['six', 'seven'])
#     print("After Extend Operations: ", friends)
    






# friends[5] = 6
# print(friends)


# # List Functions
# print('-------- LIST FUNCTIONS -----------')
# lucky_number = [4, 3, 5 , 1 , 9]
# friends = ['one', 'two', 'three', 'three','four','five']
# print('friends', friends)
# print('lucky_number', lucky_number)



# friends.insert(0, 'zero')
# print('Insert record at postion 0th: ',friends)

# friends.append('six')
# print('Append record: ', friends)

# friends.extend(lucky_number) # add another list 
# print('Extend list with adding another list: ',friends)

# friends.remove('six')
# print('Remove element : six ',friends)

# friends.pop() # get rid of last element
# print('Pop method', friends)

# friends.index('three')
# print('Find the index for element, three :', friends.index('three'))

# print(friends.count('three')) # count the value 'three'

# lucky_number.sort()
# print(lucky_number)

# lucky_number.reverse()
# print('reverse ',lucky_number)

# lucky_numbers = lucky_number.copy()
# print('lucky_numbers', lucky_numbers)


# List Comprehension - Process records efficiently 

#List Comprehension is a shorter and cleaner way to create a new list from an existing iterable (such as a list, range, or string).
# Instead of writing multiple lines using a for loop, you can write everything in a single line.

# 1. Traditional approach (using for loop), 
# Suppose you want to create a list of numbers from 1 to 10.

numbers = []

for num in range(1, 11):
    numbers.append(num)

print(numbers)

# 2. Using List Comprehension : The same code can be written in one line:


numbers = [num for num in range(1, 11)]

print(numbers)

#Syntax:
# new_list = [expression for item in iterable]

# Understand each part:
# Part	Meaning
# expression	What you want to store
# item	Variable representing each element
# iterable	List, range, string, etc.

# 3. List Comprehension with conditions (if)

even_numbers = [num for num in range(1, 11) if num % 2 == 0]

print(even_numbers)


# 6. List Comprehension with if-else

numbers = [1, 2, 3, 4, 5]

result = ["Even" if num % 2 == 0 else "Odd" for num in numbers]

print(result)

# Notice the difference:
# - if at the end filters elements.
# - if-else before the for decides what value to store.

# 4. List Comprehension with calculations

squares = [num ** 2 for num in range(1, 6)]

print(squares)

# 5. List Comprehension with strings

names = ["prakash", "sneha", "rahul"]

uppercase_names = [name.upper() for name in names]

print(uppercase_names)



# 7. Practical Data Engineering example

amounts = [1000, 2500, 500, 4000, 1500]

high_value_transactions = [amount for amount in amounts if amount >= 2000]

print(high_value_transactions)