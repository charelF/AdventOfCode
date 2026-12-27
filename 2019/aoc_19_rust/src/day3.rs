use std::io::Result;
use std::collections::HashSet;


pub fn run() -> Result<()> {
    let input = std::fs::read_to_string("src/input/3")?;
    
    let p1 = input.lines()
    .map(line_to_set)
    .reduce(|a, b| &a & &b)
    .into_iter()
    .flatten()
    .map(|(x, y)| x.abs() + y.abs())
    .min();

    println!("p1: {p1:?}");

    Ok(())
}

fn line_to_set(line: &str) -> HashSet<(i32, i32)> {
    let mut current  = (0, 0);
    let mut points = HashSet::new();

    for word in line.split(",") {
        let (diff, dist) = word_to_dir(word);
        for _ in 1..=dist {
            current = (current.0 + diff.0, current.1 + diff.1); 
            points.insert(current);
        }
    }
    return points
}

fn word_to_dir(word: &str) -> ((i32, i32), i32) {
    let mut chars = word.chars();
    let dir = chars.next();
    let dist = chars.as_str().parse::<i32>().expect("invalid distance");
    return (match dir {
        Some('U') => (1, 0),
        Some('D') => (-1, 0),
        Some('R') => (0, 1),
        Some('L') => (0, -1),
        _ => panic!("never")
    }, dist)
}


/*

Lessons learned

String owns its text. &str borrows text.















*/