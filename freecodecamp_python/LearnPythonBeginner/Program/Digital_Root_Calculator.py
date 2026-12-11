
numbers = input('Enter the number :')

num = 0
for i in numbers:
    num = num + int(i)

print("\nTotal sum of Entered Number is: ", num) 

while num >=10:
    total = 0

    for i in str(num):
        total = total + int(i)


    num = total

print('\nFinal Single Digit Number: ' , num)




