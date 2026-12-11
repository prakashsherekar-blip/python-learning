
names = 'Prakash'

for letters in names:
    print(letters)

friedns = ['Prashant', 'Akshay', 'Utkarsh', 'Varun']

for friend in friedns:
    print(friend)

for index in range(10):
    print(index)
print('------------------------')
for index in range(3, 10):
    print(index)

print('------------------------')

for index in range(3, 30+(1*3), 3):
    print(index)

print('------------------------')

for index in range(len(friedns)):
    print(friedns[index])

print("-------------------------")

for i in range(5):
    if i == 0:
        print("First Iterations", i)
    else:
        print("Not Iterations", i)