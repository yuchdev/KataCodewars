package katas.kyu8;

// Kata: Sum of positive (8 kyu)
// https://www.codewars.com/kata/5715eaedb436cf5606000381
public class SumOfPositive {
    public static int sum(int[] values) {
        int sum = 0;
        for (int value : values) {
            if (value > 0) {
                sum += value;
            }
        }
        return sum;
    }

    public static void main(String[] args) {
        if (sum(new int[]{1, -4, 7, 12}) != 20
                || sum(new int[]{-1, -2, 0}) != 0
                || sum(new int[]{}) != 0 || sum(new int[]{1, 2, 3}) != 6) {
            throw new AssertionError("Sum of positive: test failed");
        }
        System.out.println("Sum of positive: all tests passed");
    }
}
