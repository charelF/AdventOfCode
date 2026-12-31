mod day1;
mod day2;
mod day3;
mod day4;
mod day8;

macro_rules! run_day {
    ($day:ident) => {{
        println!("{}", stringify!($day));
        $day::run().unwrap();
        println!()
    }};
}

fn main() {
    run_day!(day1);
    run_day!(day2);
    run_day!(day3);
    run_day!(day4);
    run_day!(day8);
}
