from enum import nonmember

red = 240
green = 100
blue = 70
square_color = (red, green, blue, 0.5)

for index in range(len(square_color)):
    print(f'The primary at index {index} is {square_color[index]}')

for primary in square_color:
    print(f'The current primary is {primary}')

for idx, primary in enumerate(square_color):
    if idx == 0:
        print(f'The red primary is {primary}')
    elif idx == 1:
        print(f'The green primary is {primary}')
    elif idx == 2:
        print(f'The blue primary is {primary}')
    else:
        print(f'The alpha primary is {primary}')

primary_names = ('red', 'green', 'blue')
for idx, primary in enumerate(square_color):
    print(f'The {primary_names[idx]} primary is {primary}')
