const start = performance.now();

const fs = require('fs')

const data = fs.readFileSync('input', 'utf8').trim()

const freq = new Map([
    ['r', 0],
    ['o', 0],
    ['y', 0],
    ['g', 0],
    ['b', 0],
    ['v', 0]
]);

const walk = 'roygbv';
let new_str = "";
let pos = 0;
let tot_diff = 0;
let diff = 0;

for (const ch of data)
    if (walk.includes(ch))
    freq.set(ch, (freq.get(ch) ?? 0)+1)

for (const [ch,count] of [...freq].reverse())
{
    if (ch === 'r')
        new_str = ch.repeat(count) + new_str;
    else
        new_str += ch.repeat(count);
}

for (const ch of new_str) {
    let new_pos = walk.indexOf(ch);
    if (new_pos <= pos)
        diff = walk.length - pos + new_pos;
    else
        diff = new_pos - pos;

    tot_diff += diff;
    pos = new_pos;
}

console.log(tot_diff);

const end = performance.now();

console.log(`Elapsed time: ${end - start} ms`);