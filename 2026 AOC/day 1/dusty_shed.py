import time 

start = time.perf_counter()

freq = {}

with open('input_large.txt','r') as f:
    for num in f:
        num = int(num.strip())
        if num in freq:
            freq[num] += 1
        else:
            freq[num] = 1

sorted_num = sorted(freq, key=lambda x: freq[x], reverse=True)

print("3 most common:", sorted_num[:3])
print("3 least common:", sorted_num[-3:])

end = time.perf_counter()

print(f"Sort time: {(end-start)* 1000:.6f} ms")