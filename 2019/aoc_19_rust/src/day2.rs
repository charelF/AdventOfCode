use std::io::Result;

pub fn run() -> Result<()> {
    let input = std::fs::read_to_string("src/input/2")?;
    let mut program: Vec<usize> = input
        .trim_end()
        .split(',')
        .map(|s| s.parse::<usize>().unwrap())
        .collect();

    program[1] = 12;
    program[2] = 2;
    let ran = int_code_run(program);

    println!("p1: {}", ran[0]);

    Ok(())
}

// Receives a program p and runs intcode on it, returns the result
pub fn int_code_run(mut program: Vec<usize>) -> Vec<usize> {
    for i in (0..program.len()).step_by(4) {
        match program[i] {
            1 => {
                let dest = program[i+3];
                program[dest] = program[program[i+1]] + program[program[i+2]]
            },
            2 => {
                let dest = program[i+3];
                program[dest] = program[program[i+1]] * program[program[i+2]]
            },
            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {program:?}"),
        }
    }
    program
}