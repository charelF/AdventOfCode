use std::collections::{HashMap, HashSet};
use std::io::Result;

pub fn run() -> Result<()> {
    let input = std::fs::read_to_string("src/input/3")?;

    let p1 = input
        .lines()
        .map(line_to_set)
        .reduce(|a, b| &a & &b) // we fold the sets into themselves with set intersection
        .into_iter()
        .flatten()
        .map(|(x, y)| x.abs() + y.abs()) // then we map each coordinate to its l1 norm (manhattan distance)
        .min();

    println!("p1: {p1:?}");

    let p2 = input
        .lines()
        .map(line_to_trace)
        // we reduce the maps, by taking the intersection of their keys and the sum of their steps
        .reduce(|mut a, b| {
            a.retain(|key, sum| {
                let Some(&value) = b.get(key) else {
                    return false;
                };
                *sum += value;
                true
            });
            a
        })
        .and_then(|totals| totals.into_values().min());

    println!("p2: {p2:?}");

    Ok(())
}

fn line_to_set(line: &str) -> HashSet<(i32, i32)> {
    let mut current = (0, 0);
    let mut points = HashSet::new();

    for word in line.split(",") {
        let (diff, dist) = word_to_dir(word);
        for _ in 1..=dist {
            current = (current.0 + diff.0, current.1 + diff.1);
            points.insert(current);
        }
    }
    return points;
}

fn line_to_trace(line: &str) -> HashMap<(i32, i32), i32> {
    let mut current = (0, 0);
    let mut points = HashMap::new();

    let mut steps = 0;
    for word in line.split(",") {
        let (diff, dist) = word_to_dir(word);
        for _ in 1..=dist {
            current = (current.0 + diff.0, current.1 + diff.1);
            steps += 1;
            // get the entry, and only if its empty, inser step count
            points.entry(current).or_insert(steps);
        }
    }
    return points;
}

fn word_to_dir(word: &str) -> ((i32, i32), i32) {
    let mut chars = word.chars();
    let dir = chars.next();
    let dist = chars.as_str().parse::<i32>().expect("invalid distance");
    return (
        match dir {
            Some('U') => (1, 0),
            Some('D') => (-1, 0),
            Some('R') => (0, 1),
            Some('L') => (0, -1),
            _ => panic!("never"),
        },
        dist,
    );
}

/*
Lessons learned

(1)
String owns its text. &str borrows text.

(2)
In python, we can have lambda like this: 

squares = list(map(lambda n: n * n, [1, 2, 3]))

in rust, the equivalent would be

let squares = [1, 2, 3].into_iter().map(|n| n * n).collect();

So:  |n| n * n == lambda n: n * n
*/
