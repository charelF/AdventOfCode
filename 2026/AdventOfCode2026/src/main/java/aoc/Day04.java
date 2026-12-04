package aoc;

public final class Day04 implements Day {
    @Override
    public String part1(String input) {
        return "";
    }

    @Override
    public String part2(String input) {
        return "";
    }

    //    private enum Color {
    //        r, o, y, g, b, v;
    //    }

    // function to return all combinations of
    // but given a subset of required colors and a length
    // e.g. call f(subset={r,o}, total-lentgh={5}}, then i want it to return (ro, roror), (roo, rooro), (rro, rrorr)
    // actually just looking at these, probably we can be smart and reduce the space of options a lot since e.g.
    // ro == or, since we can start and end anytime with the printing? but most safe to do this once we solve this

    private record Candidate(String instruction, String pattern) {}
}
