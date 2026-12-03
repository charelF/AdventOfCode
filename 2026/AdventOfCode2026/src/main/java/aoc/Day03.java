package aoc;

public final class Day03 implements Day {

    private char[][] process(String input) {
        // char[][]::new is shorthand for n -> new char[n][], which creates an array with n slots
        // NOTE: Java has no true 2D arrays. The thing we create is a char[][], but there is no guarantee that
        // each row has the same size.
        // char[][] is just an array of references to individual char[] objects, they are not connected.
        return input.lines().map(String::toCharArray).toArray(char[][]::new);
    }

    @Override
    public String part1(String input) {
        char[][] M = process(input);
        int n = M.length; // we can heavily rely on guarantee that the input is square

        int squares = 0;
        for (int i = 0; i < n - 1; i++) {
            for (int j = 0; j < n - 1; j++) {
                if (M[i][j] == '.') continue;

                for (int k = 1; k < n - i && k < n - j; k++) {
                    if (M[i + k][j] == '#' && M[i][j + k] == '#' && M[i + k][j + k] == '#') squares++;
                }
            }
        }

        return String.valueOf(squares);
    }

    @Override
    public String part2(String input) {
        char[][] M = process(input);
        int n = M.length; // we can heavily rely on guarantee that the input is square

        // Solution: same as part 1, except that we also add a rotation parameter, which walks back (testing right-wards
        // rotation, mimicing the examples given).
        int squares = 0;
        for (int i = 0; i < n - 1; i++) {
            for (int j = 0; j < n - 1; j++) {
                for (int k = 1; k < n - i && k < n - j; k++) {
                    for (int rot = 0; rot < k; rot++) {
                        if (M[i][j + rot] == '#'
                                && M[i + k - rot][j] == '#'
                                && M[i + rot][j + k] == '#'
                                && M[i + k][j + k - rot] == '#') {
                            squares++;
                        }
                    }
                }
            }
        }

        return String.valueOf(squares);
    }
}
