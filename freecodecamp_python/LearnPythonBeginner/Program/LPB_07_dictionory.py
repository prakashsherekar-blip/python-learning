
monthsConversions = {
    'jan': 'January',
    'feb': 'February',
    'mar': 'March',
    'apr': 'April',
    'may': 'May',
    'jun': 'June',
    'jul': 'July',
    'aug': 'August',
    'sep': 'September',
    'oct': 'October',
    'nov': 'November',
    'dec': 'December'
}

# print(monthsConversions['jan']) # method 1 

# print(monthsConversions.get(('MAR').lower(), 'Not a valid key'))

# result = [monthsConversions.get(month,'Invalid')
#       for month in ['jan', 'feb','nov','jul','dec']]
# print(result)

# months = ['jan', 'feb','nov','jul','dec']
# for month in months: 
#     print(month)


# print(monthsConversions.get(month,'Invalid')) # Get value using key and if not found we use default
# print(monthsConversions.keys()) # Return all keys 
# print(monthsConversions.values()) # Return all values
# print(monthsConversions.items()) # Return key-value pairs
# monthsConversions.update({'nov' : 'prakash'}) # Add or update values
# print(monthsConversions.get('nov')) 
# monthsConversions.update({'sun' : 'Sunday'}) # Newly add key 'sun'
# print(monthsConversions.get('sun')) 
# monthsConversions.pop('sun') # Remove specified key
# print(monthsConversions.items())
# monthsConversions.popitem() # Remove last inserted item
# print(monthsConversions.items())
# new_monthsConversions = monthsConversions.copy() # Create shallow copy
# print(new_monthsConversions)
# new_monthsConversions.clear() # Remove all elements
# print(new_monthsConversions)
# monthsConversions.setdefault('city', 'Pune')
# print(monthsConversions.items())

months = ['jan', 'feb', 'mar', 'apr']

result = dict.fromkeys(months, 0)

print(result)