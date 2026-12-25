"""Descending Order (7 kyu): https://www.codewars.com/kata/5467e4d82edf8bbf40000155"""


def descending_order(number: int) -> int:
    return int("".join(sorted(str(number), reverse=True)))


if __name__ == "__main__":
    for number, expected in [(42145, 54421), (123456789, 987654321), (1021, 2110), (0, 0)]:
        if descending_order(number) != expected:
            raise AssertionError(f"Descending Order: failed for {number}")
    print("Descending Order: all tests passed")
