package aoc;

import java.nio.file.Files;
import java.nio.file.Path;

public class Main {
    public static void main(String[] args) throws Exception {
        int day = args.length > 0
                ? Integer.parseInt(args[0])
                : java.time.LocalDate.now().getDayOfMonth();
        String file = args.length > 1 ? args[1] : String.valueOf(day);
        String input = Files.readString(Path.of("src/main/resources", file));

        Day solution = switch (day) {
            case 1 -> new Day01V2();
            case 2 -> new Day02();
            case 3 -> new Day03();
            case 4 -> new Day04();
            case 5 -> new Day05();
            default -> throw new IllegalArgumentException("no solution for day " + day);
        };

        System.out.println("Part 1: " + solution.part1(input));
        System.out.println("Part 2: " + solution.part2(input));
    }
}
