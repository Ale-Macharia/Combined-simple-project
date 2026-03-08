import random


while True:
    name = input('Name is ' ).strip()
    if name == '':
        name = input('Name is ').strip()

    else:
        print(f'Hello {name}') 
        break 

i = [1,2,3,4]

for items in i:
    print(items)

i = random.choice(i)
print(i)
