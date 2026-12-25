"""Even or Odd (8 kyu): https://www.codewars.com/kata/53da3dbb4a5168369a0000fe"""


def even_or_odd(number: int) -> str:
    return "Even" if number % 2 == 0 else "Odd"


if __name__ == "__main__":
    for number, expected in [(2, "Even"), (3, "Odd"), (-1, "Odd"), (0, "Even")]:
        if even_or_odd(number) != expected:
            raise AssertionError(f"Even or Odd: failed for {number}")
    print("Even or Odd: all tests passed")
