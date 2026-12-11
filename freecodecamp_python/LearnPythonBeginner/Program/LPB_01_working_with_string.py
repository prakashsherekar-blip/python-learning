name = "Learn Python, PYTHON IS AMAZING, Python"

print("Learn Python, \nPYTHON IS AMAZING") # Next Line
print(name + " I like it. ") # concat
print(name[14]) # P
print(3 * "Engineer" + "ing") #EngineerEngineerEngineering

# Two or more string literals (i.e. the ones enclosed between quotes) next to each other are automatically concatenated.
print("pyth" "on") # python : This feature is particularly useful when you want to break long strings:

# This feature is particularly useful when you want to break long strings:
print('Put several strings within parentheses '
        'to have them joined together.')

# Strings can be indexed (subscripted), with the first character having index 0. There is no separate character type; a character is simply a string of size one:
word = 'Python'

#  +---+---+---+---+---+---+
#  | P | y | t | h | o | n |
#  +---+---+---+---+---+---+
#    0   1   2   3   4   5   6
#   -6  -5  -4  -3  -2  -1

print(word)
print(word.index('Python'))
print("word[0] :",word[0])  # character in position 0
print("word[5] :", word[5])  # character in position 5

# Indices may also be negative numbers, to start counting from the right:

print("word[-1] :", word[-1]) # last character
print("word[-2] :", word[-2]) # second last character
print("word[-6] :", word[-6]) 


# In addition to indexing, slicing is also supported. While indexing is used to obtain individual characters,
#  slicing allows you to obtain a substring:

print("word[0:2] :", word[0:2]) # Py characters from position 0 (included) to 2 (excluded)
print("word[2:5] :", word[2:5]) # thon characters from position 2 (included) to 5 (excluded)


#Slice indices have useful defaults; an omitted first index defaults to zero, 
# an omitted second index defaults to the size of the string being sliced.
print("word[:2] :", word[:2]) # py  # character from the beginning to position 2 (excluded)
print("word[4:] :", word[4:])   # on characters from position 4 (included) to the end
print("word[-2:] :", word[-2:])  #on  characters from the second-last (included) to the end

print(word[0:2] + word[2:]) # Python
print(word[:4] + word[4:]) # Python


#------------------------------------ string method  ----------------------------------------------
# Method	Data Engineering use

print(len(name)) # 31 
print(name.index("IS")) #21


# strip()	Remove unwanted spaces
test = "  Prakash Sherekar "
print("input: "+ test,  "\noutput: " + test.strip())

# lower()	Standardize lowercase
# upper()	Standardize uppercase
print("lower method: ", name.lower()) #  output : learn python, python is amazing
print("upper method: ", name.upper()) #  output : LEARN PYTHON, PYTHON IS AMAZING
print("check lower case: ", name.islower()) # output : False
print("check upper case: ", name.isupper()) # output : False 
print(name.upper().isupper()) # True

# replace()	Replace unwanted characters
print(name.replace("Python", "Java")) # Learn Java, PYTHON IS AMAZING

# 01 str.capitalize()
print("str.capitalize() :", name.capitalize()) #Return a copy of the string with its first character capitalized and the rest lowercased.
# 02 str.casefold()
print('straße'.casefold()) # strasse  - German lowercase letter 'ß' is equivalent to "ss"


# split()	Separate string values
email = 'psherekar21@gmail.com'
print(f'\nsplit  email :\n{email} :', email.split('@'))
print(f'Username :', email.split('@')[0], '\nDomain name', email.split('@')[1])

# join()	Combine column names
columns = ["ID", "NAME", "EMAIL"]
result = ", ".join(columns)
print(f"\nJoin method: \ninput: {columns} \noutput : {result}")


# startswith()	Identify source files
file_name = "customer_20261206.csv"
if file_name.startswith('customer'):
    print(f'File is detected startwith customer file name is :{file_name}')

# endswith()	Identify file extensions
if file_name.endswith('.csv'):
    print(f'File is detected endwith .csv the file name is :{file_name}')


# find()	Search for a substring & If the substring isn't found, find() returns -1.
file_name = 'customer_data.csv'
print(f'Position of data word in {file_name} file name',file_name.find('data'))

# isdigit()	Validate numeric strings
salary = '224000'
#print(salary.is_integer()) # salary = 224000
print(salary.isalnum()) # salary =  '224000'

# isalpha()	Validate alphabetic strings
print(salary.isalpha())

# isalnum()	Validate alphanumeric IDs
name = 'psherekar21'
print(name.isalnum())

# count()	Count delimiters
print(f'count \'e\' letter in {name}: ', name.count('e'))
# title()	Format customer names


# zfill()	Standardize IDs

customer_id = "123"
result = customer_id.zfill(6)
print(result)

# partition()	Separate string components partition() → Splits at the first occurrence of the separator.
file_name = 'customer_data.csv'
name, seperator, extension = file_name.partition('.')

print(f'name: {name}\nseperator: {seperator}\nextension: {extension}')

# rpartition() → Splits at the last occurrence of the separator.

file_name = 'customer_data_2026.csv'
print(file_name.partition('_')) # ('customer', '_', 'data_2026.csv')
print(file_name.rpartition('_')) # ('customer_data', '_', '2026.csv')

# removeprefix()	Remove a prefix
print(file_name.removeprefix('customer_'))

# removesuffix()	Remove a suffix
print(file_name.removesuffix('.csv'))
