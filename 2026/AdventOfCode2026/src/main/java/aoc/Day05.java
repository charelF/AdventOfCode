package aoc;

import java.util.*;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

public final class Day05 implements Day {

    sealed interface Button {
        String apply(String state);

        static List<Button> parse(String input) {
            return Arrays.stream(input.strip().split(" ")).map(Button::parseButton).toList();
        }

        static Button parseButton(String text) {
            Matcher m;

            if ((m = Append.PATTERN.matcher(text)).matches()) {
                return new Append(m.group(1));
            }
            if ((m = Multiply.PATTERN.matcher(text)).matches()) {
                return new Multiply(m.group(1));
            }
            if ((m = Divide.PATTERN.matcher(text)).matches()) {
                return new Divide(m.group(1));
            }
            if ((m = Replace.PATTERN.matcher(text)).matches()) {
                return new Replace(m.group(1), m.group(2));
            }
            if (Oct.PATTERN.matcher(text).matches()) {
                return new Oct();
            }
            if (Bksp.PATTERN.matcher(text).matches()) {
                return new Bksp();
            }

            throw new IllegalArgumentException("Unknown button: " + text);
        }

        record Append(String a) implements Button {
            static final Pattern PATTERN = Pattern.compile("\\[(\\d+)\\]");

            @Override
            public String apply(String state) {
                if ("0".equals(state)) {
                    return a;
                }
                return state + a;
            }
        }

        record Multiply(String a) implements Button {
            static final Pattern PATTERN = Pattern.compile("\\[\\*(\\d+)\\]");

            @Override
            public String apply(String state) {
                return String.valueOf(Long.parseLong(a) * Long.parseLong(state));
            }
        }

        record Divide(String a) implements Button {
            static final Pattern PATTERN = Pattern.compile("\\[/(\\d+)\\]");

            @Override
            public String apply(String state) {
                return String.valueOf( Long.parseLong(state) / Long.parseLong(a));
            }
        }

        record Replace(String a, String b) implements Button {
            static final Pattern PATTERN = Pattern.compile("\\[(\\d+)->(\\d+)\\]");

            @Override
            public String apply(String state) {
                return state.replace(a, b);
            }
        }

        record Oct() implements Button {
            static final Pattern PATTERN = Pattern.compile("\\[oct\\]");

            @Override
            public String apply(String state) {
                return Long.toOctalString(Long.parseLong(state));
            }
        }

        record Bksp() implements Button {
            static final Pattern PATTERN = Pattern.compile("\\[bksp\\]");

            @Override
            public String apply(String state) {
                if (state.length() == 1) {
                    return "0";
                } else {
                    return state.substring(0, state.length()-1);
                }
            }
        }

        record Nothing() implements Button {

            @Override
            public String apply(String state) {
                return state;
            }
        }
    }

    @Override
    public String part1(String input) {
        // java fucked up way to add a button to a list.
        var buttons = new ArrayList<>(Button.parse(input));
        buttons.add(new Button.Nothing());

        String state = "0";

        Set<String> results = new HashSet<>();

        for (Button a: buttons) {
            for (Button b: buttons) {
                for (Button c: buttons) {
                    results.add(c.apply(b.apply(a.apply(state))));
                }
            }
        }

        long total = results.stream().map(Long::parseLong).reduce(0L, Long::sum);
        return String.valueOf(total);
    }

    @Override
    public String part2(String input) {
        var buttons = Button.parse(input);

        Set<String> states = new HashSet<>();
        states.add("0");

        while (true) {
            Set<String> newStates = new HashSet<>(states);

            for (String state: states) {
                for (Button button : buttons) {
                    var newState = button.apply(state);
                    if (newState.length() <= 4) newStates.add(newState);
                }
            }

            if (newStates.size() == states.size()) break;

            states.addAll(newStates);
        }

        long total = states.stream().map(Long::parseLong).reduce(0L, Long::sum);
        return String.valueOf(total);
    }
}