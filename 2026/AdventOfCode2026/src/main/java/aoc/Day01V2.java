package aoc;

import java.util.Comparator;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

public record Day01V2() implements Day {

    /*
    @Override just tells the compiler this is an override of a method of the interface in this case
    Because otherwise if signature would differ due to a typo, there could be a subtle mistake where java thinks
    its actually a new method, not an overwrite.
     */
    @Override
    public String part1(String input) {
        return String.valueOf(productOf(byFrequency(input).subList(0, 3)));
    }

    @Override
    public String part2(String input) {
        List<Integer> frequencies = byFrequency(input);
        return String.valueOf(productOf(frequencies.subList(frequencies.size() - 3, frequencies.size())));
    }

    private static List<Integer> byFrequency(String input) {
        /*
        String[] arr = input.split("\n");
        String arrays are not useful here because they are a array of references
        Each reference still points at a string sitting elsewhere on the heap, so the benefits
        of using the more lower level array[] are lost

        Generally, arrays are the right choice for hot code and when int[], long[] or charp[] etc

        In this case, List<String> is more idiomatic. It is unmodifiable, cant grow/shrink/have elements replaced
        So from a language POV it also gives stronger guarantees than an String array[] where entries can be replaced

        List<String> numbers = input.lines().toList();

        But we can take it even further and combine the parsing and counting:
        */

        Map<Integer, Long> counts =
                input.lines().map(Integer::parseInt).collect(Collectors.groupingBy(n -> n, Collectors.counting()));

        /*
        Dont do this: Stream<Map.Entry<Integer, Long>> sorted = counts.entrySet().stream()....;
        Dont store Streams in a variable: They can be consumed only once, so this is accident prone. Keep on chaining.
        */
        List<Integer> sorted = counts.entrySet().stream()
                .sorted(Map.Entry.comparingByValue(Comparator.reverseOrder()))
                .map(Map.Entry::getKey)
                .toList();

        return sorted;
    }

    /*
    static
    - static means the method belongs to the class, not the instance. the method has no access to instance state
    Best practice: Make methods static if they dont need access to `this`

    long
    - long is the primitive: a 64-bit value, can't be null, no allocation.
    - Long is an object wrapping a long: can be null, costs an allocation, and == compares references instead of values.
    Best practice: Use the primitive by default. Use the Long when we need an object, like e.g. in type generics like
                   List<Long> because we cant write List<long> (we could do long[] array though..)
     */
    private static long productOf(List<Integer> numbers) {
        return numbers.stream().mapToLong(Integer::longValue).reduce(1, (a, b) -> a * b);
    }
}
