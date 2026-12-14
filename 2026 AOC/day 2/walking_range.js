const start = performance.now();

const fs = require('fs');

const data = fs.readFileSync('input','utf8').trim();

const walk = 'roygbv';
let pos = 0;
let tot_diff = 0;
let diff = 0;

for (const ch of data) {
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