x = 0
y = 0

with open('input', 'r') as f:
    grid = [list(line.strip()) for line in f]

width = len(grid[0])
height = len(grid)
square_count = 0

while y < height-1:
    while x < width-1:

        if grid[y][x] == '#':                          
            a,b=x,y                                     
            while x < width-1 and y < height-1:      

                if x+1 < width and grid[b][x+1] == '#': 

                    if y+1 < height and grid[y+1][a] == '#':

                        if grid[y+1][x+1] == '#':
                            square_count += 1  
                            print((a,b),(x+1,b),(a,y+1),(x+1,y+1))  
                x+=1
                y+=1

            x,y=a,b

        x+=1
    y+=1
    x=0


               
print(square_count)
print()