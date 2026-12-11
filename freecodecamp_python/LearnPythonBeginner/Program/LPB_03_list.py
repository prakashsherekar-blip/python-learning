
# List 
# Mutable 
# ordered 
# Duplicate 
# contain different data type 
print('-------- LIST -----------')

friends = ['one', 'two', 'three', 'four','five']

# print('First index : ', friends[0], '\nLast index : '+friends[-1])
# print(friends[1:3])

# print("Friends List: ", friends)
# friends.append(['six', 'seven']) # ['one', 'two', 'three', 'four', 'five', ['six', 'seven']]
# print("After Append Operation: ",friends)

# friends.extend(['six', 'seven'])
# print("After Extend Operations: ", friends)

operation ='append'
print("Friends List: ", friends)
if operation == "append":
    friends.append(['six', 'seven']) # ['one', 'two', 'three', 'four', 'five', ['six', 'seven']]
    print("After Append Operation: ",friends)
else:
    friends.extend(['six', 'seven'])
    print("After Extend Operations: ", friends)
    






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


