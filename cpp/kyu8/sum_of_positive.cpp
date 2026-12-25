// Kata: Sum of positive (8 kyu)
// https://www.codewars.com/kata/5715eaedb436cf5606000381

#include <iostream>
#include <stdexcept>
#include <vector>

int positive_sum(const std::vector<int>& values)
{
    int sum = 0;
    for (int value : values) {
        if (value > 0) {
            sum += value;
        }
    }
    return sum;
}

int main()
{
    if (positive_sum({1, -4, 7, 12}) != 20 ||
        positive_sum({-1, -2, 0}) != 0 ||
        positive_sum({}) != 0 || positive_sum({1, 2, 3}) != 6) {
        throw std::runtime_error("Sum of positive: test failed");
    }

    std::cout << "Sum of positive: all tests passed\n";
}
