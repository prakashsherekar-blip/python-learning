

try:
    Value = 10/0
    number = int(input('Enter the number: '))
    print(number)
except ZeroDivisionError as err:
    #print('Divided by zero')
    print(err)
except ValueError:
    print('Invalid Input')
