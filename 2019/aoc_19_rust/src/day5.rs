use std::{io::Result, println};

use crate::utils::read_to_vec;

pub fn run() -> Result<()> {
    let program: Vec<usize> = read_to_vec("src/input/2")?;

    Ok(())
}

// Receives a program p and runs intcode on it, returns the result
pub fn intcode_d5(mut program: Vec<usize>) -> Vec<usize> {
    let mut i = 0;
    loop {
        if i >= program.len() { break }
        match program[i] {
            1 => {
                let dest = program[i+3];
                program[dest] = program[program[i+1]] + program[program[i+2]];
                i += 4;
            },
            2 => {
                let dest = program[i+3];
                program[dest] = program[program[i+1]] * program[program[i+2]];
                i += 4;
            },
            3 => {

            }
            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {program:?}"),
        }
    }
    program
}