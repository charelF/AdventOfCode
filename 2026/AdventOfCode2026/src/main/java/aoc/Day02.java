package aoc;

import java.util.Comparator;
import java.util.List;

public record Day02() implements Day {

    // The enum Color is private as its only used in Day02; for its members it means that whatever we put, public
    // private or nothing, Day02 and only Day02 can always see it, so we just leave the visibility modifiers off
    private enum Color {
        RED,
        ORANGE,
        YELLOW,
        GREEN,
        BLUE,
        VIOLET;

        int distanceTo(Color next) {
            return ((next.ordinal() - this.ordinal() + 5) % 6) + 1;
        }

        static Color of(char c) {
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

        /**
         * The most expensive way to order them is by sorting the colors according to their distance to the RED
         * This means, RED comes first (RED -> RED == 6 == max)
         * Then comes VIOLET: (RED -> VIOLET == 5) and so forth
         * <p>
         * So if a = RED and b = VIOLET, then we do Integer.compare(RED->RED, RED->VIOLET) = compare(6, 5) = 1 because
         * 6 > 5. And we invert that, so turns into - 1, so this means a before b so RED will come before VIOLET
         */
        static final Comparator<Color> mostExpensive = (a, b) -> -Integer.compare(RED.distanceTo(a), RED.distanceTo(b));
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

    /**
     * To find the most expensive sequence, we just need to sort all colors in this order:
     * RED -> VIOLET -> BLUE -> GREEN -> YELLOW -> ORANGE
     * Could be done in multiple ways
     * - [x] custom comparator
     * - [ ] adding a value to each enum entry like RED(6), VIOLET(5) or just reordering the enum to VIOLET ... RED
     */
    @Override
    public String part2(String input) {
        return String.valueOf(computeTotalDistance(
                toColors(input).stream().sorted(Color.mostExpensive).toList()));
    }
}
