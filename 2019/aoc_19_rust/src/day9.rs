use std::collections::{HashMap, VecDeque};
use std::{io::Result, println};

use crate::utils::read_to_vec;

pub fn run() -> Result<()> {
    let program: Vec<i64> = read_to_vec("src/input/9")?;

    let p1 = intcode_d9(program.clone(), VecDeque::from([1]));
    println!("p1: {}", p1.back().unwrap());

    Ok(())
}

fn intcode_d9(mut program: HashMap<usize, i64>, mut inputs: VecDeque<i64>) -> VecDeque<i64> {
    let mut i = 0;
    let mut outputs = VecDeque::new();
    let mut rb = 0;
    loop {
        if i >= program.len() {
            break;
        }

        let instr = program[i];
        let opcode = instr % 100;
        // 0 - position mode. 1 - immediate mode. 2 - relative mode.
        let modes = ((instr / 100) % 10, (instr / 1000) % 10);

        match opcode {
            1 => {
                let dest = program[i + 3] as usize;
                let param1 = get_param(&program, i + 1, modes.0, rb);
                let param2 = get_param(&program, i + 2, modes.1, rb);
                program[dest] = param1 + param2;
                i += 4;
            }
            2 => {
                let dest = program[i + 3] as usize;
                let param1 = get_param(&program, i + 1, modes.0, rb);
                let param2 = get_param(&program, i + 2, modes.1, rb);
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
                let target = get_param(&program, i + 1, modes.0, rb);
                outputs.push_back(target);
                i += 2;
            }
            5 => {
                let param1 = get_param(&program, i + 1, modes.0, rb);
                if param1 != 0 {
                    i = get_param(&program, i + 2, modes.1, rb) as usize;
                } else {
                    i += 3;
                }
            }
            6 => {
                let param1 = get_param(&program, i + 1, modes.0, rb);
                if param1 == 0 {
                    i = get_param(&program, i + 2, modes.1, rb) as usize;
                } else {
                    i += 3;
                }
            }
            7 => {
                let dest = program[i + 3] as usize;
                let param1 = get_param(&program, i + 1, modes.0, rb);
                let param2 = get_param(&program, i + 2, modes.1, rb);
                program[dest] = if param1 < param2 { 1 } else { 0 };
                i += 4;
            }
            8 => {
                let dest = program[i + 3] as usize;
                let param1 = get_param(&program, i + 1, modes.0, rb);
                let param2 = get_param(&program, i + 2, modes.1, rb);
                program[dest] = if param1 == param2 { 1 } else { 0 };
                i += 4;
            }
            9 => {
                rb += get_param(&program, i + 1, modes.0, rb);
            }

            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {program:?}"),
        }
    }
    outputs
}

fn get_param(program: &[i64], idx: usize, mode: i64, rb: i64) -> i64 {
    return match mode {
        0 => program[program[idx] as usize],
        1 => program[idx],
        2 => program[(rb + program[idx]) as usize],
        m => panic!("Invalid mode {m}"),
    }
}

fn vec_to_map<T>(vec: Vec<T>) -> HashMap<usize, T> {
    vec.into_iter().enumerate().collect()
}