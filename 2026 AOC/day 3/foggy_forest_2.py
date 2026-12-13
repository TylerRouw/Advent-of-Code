def dist(coord1, coord2):
    return np.sqrt(((coord2[0] - coord1[0]) ** 2) + ((coord2[1]-coord1[1]) ** 2))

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

for y in range(0,height):
    for x in range(0,width):

        if grid[y][x] == '#':

            for i in range(y,height):
                for j in range(0,x):

                    if grid[i][j] == '#':
                        left_point = (i,j)

                        for a in range(y,height):
                            for b in range(x, width):

                                if grid[a][b] == '#':
                                    right_point = (a,b)

                                    if dist(left_point, right_point) == dist(left_point, (y,x)):

                                        
               
print(square_count)
print()
print(grid)