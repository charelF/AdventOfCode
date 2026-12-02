package aoc;

import java.util.Comparator;
import java.util.List;

public record Day02() implements Day {

    public enum Color {
        RED,
        ORANGE,
        YELLOW,
        GREEN,
        BLUE,
        VIOLET;

        private int distanceTo(Color next) {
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

        static final Comparator<Color> mostExpensive = (a, b) -> {
            if (a == Color.RED) return -1;
            if (b == Color.RED) return 1;
            return b.ordinal() - a.ordinal();
        };
    }

    private static List<Color> toColors(String input) {
        return input.chars().mapToObj(c -> Color.of((char) c)).toList();
    }

    private static int computeTotalDistance(List<Color> colors) {
        var current = Color.RED;
        int total = 0;
        for (Color next : colors) {
            total += current.distanceTo(next);
            current = next;
        }
        return total;
    }

    @Override
    public String part1(String input) {
        return String.valueOf(computeTotalDistance(toColors(input)));
    }

    @Override
    public String part2(String input) {
        return String.valueOf(computeTotalDistance(
                toColors(input).stream().sorted(Color.mostExpensive).toList()));
    }
}
