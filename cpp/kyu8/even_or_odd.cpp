// Kata: Even or Odd (8 kyu)
// https://www.codewars.com/kata/53da3dbb4a5168369a0000fe

#include <iostream>
#include <stdexcept>
#include <string>

std::string even_or_odd(int number)
{
    return number % 2 == 0 ? "Even" : "Odd";
}

int main()
{
    if (even_or_odd(2) != "Even" || even_or_odd(3) != "Odd" ||
        even_or_odd(-1) != "Odd" || even_or_odd(0) != "Even") {
        throw std::runtime_error("Even or Odd: test failed");
    }

    std::cout << "Even or Odd: all tests passed\n";
}
