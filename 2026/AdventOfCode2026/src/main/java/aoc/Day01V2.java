package aoc;

import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public record Day01V2(String input) implements Day {
    private List<Integer> byFrequency() {
        /*
         * String[] arr = input.split("\n");
         * String arrays are not useful here because they are a array of references
         * Each reference still points at a string sitting elsewhere on the heap, so the benefits
         * of using the more lower level array[] are lost
         *
         * Generally, arrays are the right choice for hot code and when int[], long[] or charp[] etc
         *
         * In this case, List<String> is more idiomatic. It is unmodifiable, cant grow/shrink/have elements replaced
         * So from a language POV it also gives stronger guarantees than an String array[] where entries can be replaced
         * 
         * List<String> numbers = input.lines().toList();
         * 
         * But we can take it even further and combine the parsing and counting:
         */
        Map<Integer, Long> counts = 
                input.lines()
                    .map(Integer::parseInt)
                    .collect(Collectors.groupingBy(n -> n, Collectors.counting()));

        Stream<Map.Entry<Integer, Long>> sorted = 
                counts.entrySet().stream()
                    .sorted(Map.Entry.comparingByValue(Comparator.reverseOrder()));
                    
        
        return sorted.map(Map.Entry::getKey).toList();
    }
    
    private static long productOf(List<Integer> numbers) {
        return numbers.stream().mapToLong(Integer::longValue).reduce(1, (a, b) -> a * b);
    }
    

    public String part1() {
        return String.valueOf(productOf(byFrequency().subList(0, 3)));
    }

    public String part2() {
        List<Integer> frequencies = byFrequency();
        return String.valueOf(productOf(frequencies.subList(frequencies.size() - 3, frequencies.size())));
    }
}
