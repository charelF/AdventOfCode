use std::collections::{HashMap, VecDeque};
use std::{io::Result, println};

use crate::utils::read_to_vec;

pub fn run() -> Result<()> {
    let program: Vec<i64> = read_to_vec("src/input/9")?;
    let memory = vec_to_map(program);

    let p1 = intcode_d9(memory.clone(), VecDeque::from([1]));
    println!("p1: {}", p1.back().unwrap());

    let p2 = intcode_d9(memory.clone(), VecDeque::from([2]));
    println!("p2: {}", p2.back().unwrap());

    Ok(())
}

fn intcode_d9(mut memory: HashMap<usize, i64>, mut inputs: VecDeque<i64>) -> VecDeque<i64> {
    let mut i = 0;
    let mut outputs = VecDeque::new();
    let mut rb = 0;
    loop {
        let instr = read(&memory, i);
        let opcode = instr % 100;
        // 0 - position mode. 1 - immediate mode. 2 - relative mode.
        let modes = (
            (instr / 100) % 10,
            (instr / 1000) % 10,
            (instr / 10000) % 10,
        );

        match opcode {
            1 => {
                let val1 = get_value(&memory, i + 1, modes.0, rb);
                let val2 = get_value(&memory, i + 2, modes.1, rb);
                let addr = get_address(&memory, i + 3, modes.2, rb);
                write(&mut memory, addr, val1 + val2);
                i += 4;
            }
            2 => {
                let val1 = get_value(&memory, i + 1, modes.0, rb);
                let val2 = get_value(&memory, i + 2, modes.1, rb);
                let addr = get_address(&memory, i + 3, modes.2, rb);
                write(&mut memory, addr, val1 * val2);
                i += 4;
            }
            3 => {
                let addr = get_address(&memory, i + 1, modes.0, rb);
                let input = inputs.pop_front().unwrap();
                write(&mut memory, addr, input);
                i += 2;
            }
            4 => {
                let val = get_value(&memory, i + 1, modes.0, rb);
                outputs.push_back(val);
                i += 2;
            }
            5 => {
                let val1 = get_value(&memory, i + 1, modes.0, rb);
                if val1 != 0 {
                    i = get_value(&memory, i + 2, modes.1, rb);
                } else {
                    i += 3;
                }
            }
            6 => {
                let val1 = get_value(&memory, i + 1, modes.0, rb);
                if val1 == 0 {
                    i = get_value(&memory, i + 2, modes.1, rb);
                } else {
                    i += 3;
                }
            }
            7 => {
                let val1 = get_value(&memory, i + 1, modes.0, rb);
                let val2 = get_value(&memory, i + 2, modes.1, rb);
                let addr = get_address(&memory, i + 3, modes.2, rb);
                write(&mut memory, addr, if val1 < val2 { 1 } else { 0 });
                i += 4;
            }
            8 => {
                let val1 = get_value(&memory, i + 1, modes.0, rb);
                let val2 = get_value(&memory, i + 2, modes.1, rb);
                let addr = get_address(&memory, i + 3, modes.2, rb);
                write(&mut memory, addr, if val1 == val2 { 1 } else { 0 });
                i += 4;
            }
            9 => {
                rb += get_value(&memory, i + 1, modes.0, rb);
                i += 2;
            }

            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {memory:?}"),
        }
    }
    outputs
}

fn get_address(memory: &HashMap<usize, i64>, idx: i64, mode: i64, rb: i64) -> i64 {
    let param = read(memory, idx);
    match mode {
        0 => param,
        2 => rb + param,
        m => panic!("Invalid address mode {m}"),
    }
}

fn get_value(memory: &HashMap<usize, i64>, idx: i64, mode: i64, rb: i64) -> i64 {
    match mode {
        1 => read(memory, idx),
        _ => read(memory, get_address(memory, idx, mode, rb)),
    }
}

fn read(memory: &HashMap<usize, i64>, addr: i64) -> i64 {
    let addr = usize::try_from(addr).expect("invalid memory address");
    memory.get(&addr).copied().unwrap_or(0)
}

fn write(memory: &mut HashMap<usize, i64>, addr: i64, value: i64) {
    let addr = usize::try_from(addr).expect("invalid memory address");
    memory.insert(addr, value);
}

fn vec_to_map<T>(vec: Vec<T>) -> HashMap<usize, T> {
    vec.into_iter().enumerate().collect()
}
