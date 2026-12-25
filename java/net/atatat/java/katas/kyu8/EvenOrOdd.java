package katas.kyu8;

// Kata: Even or Odd (8 kyu)
// https://www.codewars.com/kata/53da3dbb4a5168369a0000fe
public class EvenOrOdd {
    public static String evenOrOdd(int number) {
        return number % 2 == 0 ? "Even" : "Odd";
    }

    public static void main(String[] args) {
        if (!evenOrOdd(2).equals("Even") || !evenOrOdd(3).equals("Odd")
                || !evenOrOdd(-1).equals("Odd") || !evenOrOdd(0).equals("Even")) {
            throw new AssertionError("Even or Odd: test failed");
        }
        System.out.println("Even or Odd: all tests passed");
    }
}
