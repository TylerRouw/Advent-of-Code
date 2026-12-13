import time
start = time.perf_counter()
freq = {'r': 0, 'o': 0, 'y': 0, 'g': 0,'b': 0, 'v': 0}
new_str = ''
walk = 'roygbv'
pos = 0
tot_diff = 0

with open('input', 'r') as f:
    for seq in f:
        seq = seq[:-1]
        for x in seq:
            freq[x] += 1

for x in reversed(freq):
    if x == 'r':
        new_str = x * freq[x] + new_str
    elif freq[x] != 0:
        new_str += x * freq[x]
  
for x in new_str:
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

print(f'Elapsed time: {(end-start)*1000:.6f} ms')
