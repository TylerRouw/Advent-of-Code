const start = performance.now();

const fs = require('fs');

const data = fs.readFileSync('input_large.txt','utf8');
const lines = data.trim().split('\n');

const freq = new Map();

for (const line of lines) {
    const num = Number(line)
    if (freq.has(num))
        freq.set(num, freq.get(num)+1);
    else
        freq.set(num, 1);
}

const sorted_freq = Array.from(freq);

sorted_freq.sort((a,b) => b[1] - a[1])

console.log("Three most common: ", sorted_freq.slice(0,3).map(x =>x[0]));
console.log("Three least common: ", sorted_freq.slice(-3).map(x =>x[0]));

const end = performance.now();

console.log(`Execution time: ${end - start} ms`);

