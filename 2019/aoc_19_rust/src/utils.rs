use std::io::{BufRead, BufReader, Result};
use std::fs::File;
use std::str::FromStr;


pub fn read_to_vec<T: FromStr>(path: &str) -> Result<Vec<T>>
where
    T::Err: std::fmt::Debug,
{
    let file = File::open(path)?;
    let mut list = Vec::new();

    for field in BufReader::new(file).split(b',') {
        let bytes = field?;
        let text = std::str::from_utf8(&bytes).unwrap();
        
        list.push(text.trim().parse::<T>().unwrap());
    }

    Ok(list)
}
