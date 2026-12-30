use std::io::Result;

pub fn run() -> Result<()> {

    Ok(())
}

// Receives a program p and runs intcode on it, returns the result
fn int_code_run(mut program: Vec<usize>) -> Vec<usize> {
    for i in (0..program.len()).step_by(4) {
        let dest = program[i+3];
        match program[i] {
            1 => program[dest] = program[program[i+1]] + program[program[i+2]],
            2 => program[dest] = program[program[i+1]] * program[program[i+2]],
            99 => break,
            other => panic!("Invalid opcode {other} at position {i}; program: {program:?}"),
        }
    }
    program
}