// Kata: Descending Order (7 kyu)
// https://www.codewars.com/kata/5467e4d82edf8bbf40000155

#include <algorithm>
#include <cstdint>
#include <functional>
#include <iostream>
#include <stdexcept>
#include <string>

std::uint64_t descendingOrder(std::uint64_t number)
{
    std::string digits = std::to_string(number);
    std::sort(digits.begin(), digits.end(), std::greater<char>{});
    return std::stoull(digits);
}

int main()
{
    if (descendingOrder(42145) != 54421 ||
        descendingOrder(123456789) != 987654321 ||
        descendingOrder(1021) != 2110 || descendingOrder(0) != 0) {
        throw std::runtime_error("Descending Order: test failed");
    }

    std::cout << "Descending Order: all tests passed\n";
}
