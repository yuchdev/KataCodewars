package katas.kyu7;

import java.util.Arrays;

// Kata: Descending Order (7 kyu)
// https://www.codewars.com/kata/5467e4d82edf8bbf40000155
public class DescendingOrder {
    public static int sortDesc(int number) {
        char[] digits = Integer.toString(number).toCharArray();
        Arrays.sort(digits);
        return Integer.parseInt(new StringBuilder(new String(digits)).reverse().toString());
    }

    public static void main(String[] args) {
        if (sortDesc(42145) != 54421 || sortDesc(123456789) != 987654321
                || sortDesc(1021) != 2110 || sortDesc(0) != 0) {
            throw new AssertionError("Descending Order: test failed");
        }
        System.out.println("Descending Order: all tests passed");
    }
}
