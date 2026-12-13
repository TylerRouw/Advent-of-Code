x = 0
y = 0

with open('input', 'r') as f:
    grid = [list(line.strip()) for line in f]

width = len(grid[0])
height = len(grid)
square_count = 0

for y in range(height-1):
    for x in range(width-1):
        if grid[y][x] == '#':                          
            a,b=x,y                                     
            while x < width-1 and y < height-1:          
                if grid[b][x+1] == '#' == grid[y+1][a] == grid[y+1][x+1]:
                    square_count += 1  
                    print((a,b),(x+1,b),(a,y+1),(x+1,y+1))  

                x+=1
                y+=1

            x,y=a,b


               
print(square_count)
print()