use std::{io::Result, println};

use crate::utils::read_to_vec;

pub fn run() -> Result<()> {
    let program = read_to_vec("src/input/2")?;

    let mut p1_program = program.clone();
    p1_program[1] = 12;
    p1_program[2] = 2;
    let p1_result = intcode_d2(p1_program);
    println!("p1: {}", p1_result[0]);

    for noun in 0..=99 {
        for verb in 0..=99 {
            let mut p2_candidate = program.clone();
            p2_candidate[1] = noun;
            p2_candidate[2] = verb;
            let p2_result = intcode_d2(p2_candidate);
            if p2_result[0] == 19690720 {
                println!("p2: {}", 100 * noun + verb);
                return Ok(());
            }
        }
    }
    Ok(())
}

// Receives a program p and runs intcode on it, returns the result
fn intcode_d2(mut program: Vec<usize>) -> Vec<usize> {
    for i in (0..program.len()).step_by(4) {
        match program[i] {
            1 => {
                let dest = program[i + 3];
                program[dest] = program[program[i + 1]] + program[program[i + 2]]
            }
            2 => {
                let dest = program[i + 3];
                program[dest] = program[program[i + 1]] * program[program[i + 2]]
            }
            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {program:?}"),
        }
    }
    program
}
