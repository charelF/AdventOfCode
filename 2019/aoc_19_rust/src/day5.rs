use std::collections::VecDeque;
use std::{io::Result, println};

use crate::utils::read_to_vec;

pub fn run() -> Result<()> {
    let program: Vec<i64> = read_to_vec("src/input/5")?;

    let p1 = intcode_d5(program.clone(), VecDeque::from([1]));
    println!("p1: {}", p1.back().unwrap());

    let p2 = intcode_d5(program.clone(), VecDeque::from([5]));
    println!("p2: {}", p2.back().unwrap());

    Ok(())
}

// Receives a program p and runs intcode on it, returns the result
pub fn intcode_d5(mut program: Vec<i64>, mut inputs: VecDeque<i64>) -> VecDeque<i64> {
    let mut i = 0;
    let mut outputs = VecDeque::new();
    loop {
        if i >= program.len() {
            break;
        }

        let instr = program[i];
        let opcode = instr % 100;
        let modes = ((instr / 100) % 10, (instr / 1000) % 10);

        match opcode {
            1 => {
                let dest = program[i + 3] as usize;
                let param1 = if modes.0 == 0 {
                    program[program[i + 1] as usize]
                } else {
                    program[i + 1]
                };
                let param2 = if modes.1 == 0 {
                    program[program[i + 2] as usize]
                } else {
                    program[i + 2]
                };
                program[dest] = param1 + param2;
                i += 4;
            }
            2 => {
                let dest = program[i + 3] as usize;
                let param1 = if modes.0 == 0 {
                    program[program[i + 1] as usize]
                } else {
                    program[i + 1]
                };
                let param2 = if modes.1 == 0 {
                    program[program[i + 2] as usize]
                } else {
                    program[i + 2]
                };
                program[dest] = param1 * param2;
                i += 4;
            }
            3 => {
                let dest = program[i + 1] as usize;
                let input = inputs.pop_front().unwrap();
                program[dest] = input;
                i += 2;
            }
            4 => {
                let target = if modes.0 == 0 {
                    program[program[i + 1] as usize]
                } else {
                    program[i + 1]
                };
                outputs.push_back(target);
                i += 2;
            },
            5 => {
                let param1 = if modes.0 == 0 {
                    program[program[i + 1] as usize]
                } else {
                    program[i + 1]
                };
                if param1 != 0 {
                    let param2 = if modes.1 == 0 {
                        program[program[i + 2] as usize]
                    } else {
                        program[i + 2]
                    };
                    i = param2 as usize;
                } else {
                    i += 3;
                }
            },
            6 => {
                let param1 = if modes.0 == 0 {
                    program[program[i + 1] as usize]
                } else {
                    program[i + 1]
                };
                if param1 == 0 {
                    let param2 = if modes.1 == 0 {
                        program[program[i + 2] as usize]
                    } else {
                        program[i + 2]
                    };
                    i = param2 as usize;
                } else {
                    i += 3;
                }
            },
            7 => {
                let dest = program[i + 3] as usize;
                let param1 = if modes.0 == 0 {
                    program[program[i + 1] as usize]
                } else {
                    program[i + 1]
                };
                let param2 = if modes.1 == 0 {
                    program[program[i + 2] as usize]
                } else {
                    program[i + 2]
                };
                program[dest] = if param1 < param2 { 1 } else { 0 };
                i += 4;
            },
            8 => {
                let dest = program[i + 3] as usize;
                let param1 = if modes.0 == 0 {
                    program[program[i + 1] as usize]
                } else {
                    program[i + 1]
                };
                let param2 = if modes.1 == 0 {
                    program[program[i + 2] as usize]
                } else {
                    program[i + 2]
                };
                program[dest] = if param1 == param2 { 1 } else { 0 };
                i += 4;
            }

            
            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {program:?}"),
        }
    }
    outputs
}
