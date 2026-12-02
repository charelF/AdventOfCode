package aoc;

import java.util.List;

public record Day02() implements Day {

    public enum Color {
        RED,
        ORANGE,
        YELLOW,
        GREEN,
        BLUE,
        VIOLET;

        private int stepsToNext(Color next) {
            return ((next.ordinal() - this.ordinal() + 5) % 6) + 1;
        }

        private static Color of(char c) {
            return switch (c) {
                case 'r' -> RED;
                case 'o' -> ORANGE;
                case 'y' -> YELLOW;
                case 'g' -> GREEN;
                case 'b' -> BLUE;
                case 'v' -> VIOLET;
                default -> throw new IllegalArgumentException("Unknown color: " + c);
            };
        }
    }

    private static List<Color> toColors(String input) {
        return ('r' + input).chars().mapToObj(c -> Color.of((char) c)).toList();
    }

    @Override
    public String part1(String input) {
        List<Color> colors = toColors(input);
        int total = 0;
        for (int i = 0; i + 1 < colors.size(); i += 1) {
            System.out.println(
                    colors.get(i).toString() + " -> " + colors.get(i + 1).toString());
            System.out.println(colors.get(i).stepsToNext(colors.get(i + 1)));

            total += colors.get(i).stepsToNext(colors.get(i + 1));
        }
        return String.valueOf(total);
    }

    @Override
    public String part2(String input) {
        return "";
    }
}
