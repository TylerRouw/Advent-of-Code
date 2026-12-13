#
#
# This solution does not work, overcomplicates the problem, and was abandoned. 
# 
#

import numpy as np

def dist(coord1, coord2):
    return np.sqrt(((coord2[0] - coord1[0]) ** 2) + ((coord2[1]-coord1[1]) ** 2))

y = 0
coords = []
square_count = 0
top_left = (0,0)
top_right = (0,0)
bot_left = (0,0)
bot_right = (0,0)
squares = set(())

with open('input','r') as f:
    for line in f:
        x = 0
        y += 1
        for char in line: 
            x += 1
            if char == '#':
                coords.append((x,y))

print(coords, '\n')

for x in coords:
    for y in coords:
        top_left = x

        if x != y:
            if y[1] == top_left[1] and y[0] > top_left[0]:
             top_right = y

            if y[0] == top_left[0] and y[1] > top_left[1]:
                bot_left = y

            if y[1] == bot_left[1] and y[0] == top_right[0] and y[0] > bot_left[0] and y[1] > top_right[1]:
                bot_right = y

            if top_left != top_right != bot_left != bot_right:
                if dist(top_left, top_right) == dist(top_right, bot_right) and dist(top_right, bot_right) == dist(bot_right, bot_left) and dist(bot_right, bot_left) == dist(bot_left, top_left) and dist(bot_left, top_left) == dist(top_left, top_right):
                    if (top_left, top_right, bot_left, bot_right) not in squares:
                        squares.add((top_left, top_right, bot_left, bot_right))
                        print("top left is", top_left, "\ntop right is", top_right, "\nbot left is", bot_left, "\nbot right is", bot_right, "\n\nincreasing square count...\n")
                        square_count += 1
                        top_right = (0,0)
                        bot_left = (0,0)
                        bot_right = (0,0)

                    

                    

print("total_squares:", square_count)