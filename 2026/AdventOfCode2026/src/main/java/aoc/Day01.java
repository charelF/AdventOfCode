package aoc;

import java.util.*;

public record Day01() implements Day {

    private List<Map.Entry<String, Integer>> sortedEntries(String input) {
        String[] arr = input.split("\n");

        // System.out.println(Arrays.toString(arr));

        Map<String, Integer> counts = new HashMap<>();
        for (String num : arr) {
            counts.put(num, counts.getOrDefault(num, 0) + 1);
        }

        // System.out.println(counts);

        List<Map.Entry<String, Integer>> entries = new ArrayList<>(counts.entrySet());

        entries.sort(Map.Entry.comparingByValue(Comparator.reverseOrder()));

        return entries;
    }

    public String part1(String input) {
        var entries = sortedEntries(input);

        long total = 1;
        for (int i = 0; i < 3; i++) {
            total *= Integer.parseInt(entries.get(i).getKey());
        }

        return String.valueOf(total);
    }

    public String part2(String input) {
        var entries = sortedEntries(input);

        long total = 1;
        for (int i = 0; i < 3; i++) {
            total *= Integer.parseInt(entries.get(entries.size() - 1 - i).getKey());
        }

        return String.valueOf(total);
    }
}
