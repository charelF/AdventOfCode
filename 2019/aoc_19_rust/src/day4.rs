use std::io::Result;

pub fn run() -> Result<()> {
    let low = 356261;
    let high = 846303;
    let mut p1 = 0;
    let mut p2 = 0;

    for num in low..=high {
        let mut adjacent_pair_found: bool = false;
        let mut non_decreasing: bool = true;
        let text = num.to_string();

        let mut digits = text.chars().map(|ch| ch.to_digit(10).unwrap() as i32);
        let mut prev = digits.next().unwrap();
        for curr in digits {
            if curr < prev {
                non_decreasing = false;
                break;
            }
            if curr == prev {
                adjacent_pair_found = true;
            }
            prev = curr;
        }

        if adjacent_pair_found && non_decreasing {
            p1 += 1
        }

        // part 2 check: at least one digit must be there exactly twice
        let exactly_twice = ('0'..='9').any(|c| text.chars().filter(|&ch| ch == c).count() == 2);

        if adjacent_pair_found && non_decreasing && exactly_twice {
            p2 += 1
        }
    }

    println!("p1: {p1}");

    println!("p2: {p2}");

    Ok(())
}

/*
Learnings

digits is a list of ints (vec of i32s)

to loop over it:
- `for n in digits`
takes ownership of the vector and gives you each i32.
We can not use digits afterwards anymore.

- `for n in &digits`
borrows the vector and gives you each &i32
We can still use digits afterwards.

- `for &n in &digits`
borrows the vector, but &n matches &i32 and copies the int into n.


*/
