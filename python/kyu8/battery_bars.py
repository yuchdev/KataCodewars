import sys


def battery_bar(percent: int) -> str:
    """
    :param percent: percentage of battery charge (0-100)
    :return: string representation of the battery bar
    :raises ValueError: if percent is not between 0 and 100
    """
    if percent < 0 or percent > 100:
        raise ValueError("Percentage must be between 0 and 100")
    bar_length: int = 5
    filled_length: int = int(bar_length * percent / 100)
    return "[" + "#" * filled_length + "." * (bar_length - filled_length) + "]"

def main():
    """
    :return: exit code
    """
    for percentage in range(0, 101, 10):
        print(f"{percentage} -> {battery_bar(percentage)}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
