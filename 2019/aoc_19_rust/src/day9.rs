use std::collections::{HashMap, VecDeque};
use std::{io::Result, println};

use crate::utils::read_to_vec;

pub fn run() -> Result<()> {
    let program: Vec<i64> = read_to_vec("src/input/9")?;

    let p1 = intcode_d9(vec_to_map(program), VecDeque::from([1]));
    println!("p1: {}", p1.back().unwrap());

    Ok(())
}

fn intcode_d9(mut program: HashMap<usize, i64>, mut inputs: VecDeque<i64>) -> VecDeque<i64> {
    let mut i = 0;
    let mut outputs = VecDeque::new();
    let mut rb = 0;
    loop {
        let instr = read(&program, i);
        let opcode = instr % 100;
        // 0 - position mode. 1 - immediate mode. 2 - relative mode.
        let modes = (
            (instr / 100) % 10,
            (instr / 1000) % 10,
            (instr / 10000) % 10,
        );

        match opcode {
            1 => {
                let param1 = get_value(&program, i + 1, modes.0, rb);
                let param2 = get_value(&program, i + 2, modes.1, rb);
                let dest = get_address(&program, i + 3, modes.2, rb);
                write(&mut program, dest, param1 + param2);
                i += 4;
            }
            2 => {
                let param1 = get_value(&program, i + 1, modes.0, rb);
                let param2 = get_value(&program, i + 2, modes.1, rb);
                let dest = get_address(&program, i + 3, modes.2, rb);
                write(&mut program, dest, param1 * param2);
                i += 4;
            }
            3 => {
                let dest = get_address(&program, i + 1, modes.0, rb);
                let input = inputs.pop_front().unwrap();
                write(&mut program, dest, input);
                i += 2;
            }
            4 => {
                let target = get_value(&program, i + 1, modes.0, rb);
                outputs.push_back(target);
                i += 2;
            }
            5 => {
                let param1 = get_value(&program, i + 1, modes.0, rb);
                if param1 != 0 {
                    i = get_value(&program, i + 2, modes.1, rb);
                } else {
                    i += 3;
                }
            }
            6 => {
                let param1 = get_value(&program, i + 1, modes.0, rb);
                if param1 == 0 {
                    i = get_value(&program, i + 2, modes.1, rb);
                } else {
                    i += 3;
                }
            }
            7 => {
                let param1 = get_value(&program, i + 1, modes.0, rb);
                let param2 = get_value(&program, i + 2, modes.1, rb);
                let dest = get_address(&program, i + 3, modes.2, rb);
                write(&mut program, dest, if param1 < param2 { 1 } else { 0 });
                i += 4;
            }
            8 => {
                let param1 = get_value(&program, i + 1, modes.0, rb);
                let param2 = get_value(&program, i + 2, modes.1, rb);
                let dest = get_address(&program, i + 3, modes.2, rb);
                write(&mut program, dest, if param1 == param2 { 1 } else { 0 });
                i += 4;
            }
            9 => {
                rb += get_value(&program, i + 1, modes.0, rb);
                i += 2;
            }

            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {program:?}"),
        }
    }
    outputs
}

fn get_address(program: &HashMap<usize, i64>, idx: i64, mode: i64, rb: i64) -> i64 {
    let param = read(program, idx);
    match mode {
        0 => param,
        2 => rb + param,
        m => panic!("Invalid address mode {m}"),
    }
}

fn get_value(program: &HashMap<usize, i64>, idx: i64, mode: i64, rb: i64) -> i64 {
    match mode {
        1 => read(program, idx),
        _ => read(program, get_address(program, idx, mode, rb)),
    }
}

fn read(program: &HashMap<usize, i64>, addr: i64) -> i64 {
    let addr = usize::try_from(addr).expect("invalid memory address");
    program.get(&addr).copied().unwrap_or(0)
}

fn write(program: &mut HashMap<usize, i64>, addr: i64, value: i64) {
    let addr = usize::try_from(addr).expect("invalid memory address");
    program.insert(addr, value);
}

fn vec_to_map<T>(vec: Vec<T>) -> HashMap<usize, T> {
    vec.into_iter().enumerate().collect()
}
