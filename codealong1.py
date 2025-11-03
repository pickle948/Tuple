# Player position of a 2d grid
player_position = (10,20)
cursor_position = (25,)
empty_tuple = ()
player_position_3d = (10,20,30)
# index:               0  1  2

print(f'player_position is {player_position}')
print(f'cursor_position is {cursor_position}')
print(f'empty_tuple is {empty_tuple}')
print(f'player_position_3d is {player_position_3d}')

print(f'X coordinate is {player_position_3d[0]}')

for index in range(3):          # 0, 1, 2
    print(f'Index {index} is {player_position_3d[index]}')