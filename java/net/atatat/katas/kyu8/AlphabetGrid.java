package katas.kyu8;

public class AlphabetGrid {

    /**
     * Given a line size and a symbol, return the position of the symbol in an alphabet grid.
     * The alphabet grid is a 2D representation of the English alphabet, where each row contains 'lineSize' letters.
     * For example, if lineSize is 5, the grid would look like this:
     *  a b c d e
     *  f g h i j
     *  k l m n o
     *  p q r s t
     *  u v w x y
     *  z
     * The position of the symbol is calculated as follows:
     * - The first letter (a) is at position 1.
     * - The second letter (b) is at position 2, and so on.
     *
     * @param symbol The character whose position needs to be found.
     * @param lineSize The number of letters in each row of the grid.
     * @return The row and column of c in this grid as a 2-tuple, ordered (row, column)
     */
    public static int[] alphabet(char symbol, int lineSize) {
        int positionInAlphabet = symbol - 'a' + 1;
        int row = (positionInAlphabet - 1) / lineSize + 1;
        int col = (positionInAlphabet - 1) % lineSize + 1;
        return new int[]{row, col};
    }

    public static void main(String[] args) {
        int lineSize = 13;
        char symbol = 'z';
        int[] position = alphabet(symbol, lineSize);
        System.out.println("The position of " + symbol + " in the alphabet grid is: (" + position[0] + ", " + position[1] + ")");

    }
}
