
# Calculator

num1 = float(input("Enter the value: "))
op = input("Enter the Operator: ")
num2 = float(input("Enter another value: "))


if op == '+':
    print('Addition of Numbers: ', num1 + num2)
elif op =='-':
    print('Subraction of Numbers: ', num1 -  num2)
elif op =='/':
    print('Division of Numbers: ', num1 / num2)
elif op == '*':
    print('Multiplication of Numbers: ', num1 * num2)
else:
    print("Invalid Operator!")