"""Sum of positive (8 kyu): https://www.codewars.com/kata/5715eaedb436cf5606000381"""


def positive_sum(values: list[int]) -> int:
    return sum(value for value in values if value > 0)


if __name__ == "__main__":
    for values, expected in [([1, -4, 7, 12], 20), ([-1, -2, 0], 0), ([], 0), ([1, 2, 3], 6)]:
        if positive_sum(values) != expected:
            raise AssertionError(f"Sum of positive: failed for {values}")
    print("Sum of positive: all tests passed")
