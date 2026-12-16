use std::fs::File;
use std::io::{BufRead, BufReader};
use std::time::Instant;

fn main()
{
    let start = Instant::now();
    let file = File::open("input").unwrap();
    let reader = BufReader::new(file);

    let walk = "roygbv";
    let mut pos = 0;
    let mut tot_diff = 0;

    for line in reader.lines() {
        let line = line.unwrap();

        for ch in line.chars() {
            let new_pos = walk.find(ch).unwrap();
            let diff = if new_pos <= pos {
                walk.len() - pos + new_pos
            } else {
                new_pos - pos
            };
            tot_diff += diff;
            pos = new_pos;
        }
    }
    println!("{}", tot_diff);
    let elapsed = start.elapsed();
    println!("Elapsed time: {:.6} ms", elapsed.as_secs_f64() * 1000.0)
}