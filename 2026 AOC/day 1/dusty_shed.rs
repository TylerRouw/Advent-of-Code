use std::fs::File;
use std::io::{BufRead, BufReader};
use std::collections::HashMap;
use std::time::Instant;

fn main() {
    let start = Instant::now();
    let file = File::open("input_large.txt").unwrap();
    let reader = BufReader::new(file);
    let mut freq: HashMap<i32, i32> = HashMap::new();

    for line in reader.lines() {
        let num: i32 = line.unwrap().trim().parse().unwrap();
        *freq.entry(num).or_insert(0) += 1;
    }

    let mut sorted_freq: Vec<(i32,i32)> = freq.into_iter().collect();
    sorted_freq.sort_unstable_by(|a, b| b.1.cmp(&a.1));

    println!("Most common: {:?}", &sorted_freq[..3]);
    println!("Least common: {:?}", &sorted_freq[sorted_freq.len() -3..]);

    let elapsed = start.elapsed();

    println!("Execution time: {:.6} ms", elapsed.as_secs_f64() * 1000.0);
}