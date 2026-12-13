import time 

start = time.perf_counter()

walk = 'roygbv'
pos = 0
tot_diff = 0

with open('input','r') as f:
    for seq in f:
        for x in seq:
            if x in walk:
                new_pos = walk.find(x)
                if new_pos <= pos:
                    diff = len(walk[pos:]) + len(walk[:new_pos])
                else:
                    diff = len(walk[pos:new_pos])

                tot_diff += diff
                pos = new_pos

print(tot_diff)

end = time.perf_counter()

print(f"Elapsed time: {(end-start)*1000:.6f} ms")