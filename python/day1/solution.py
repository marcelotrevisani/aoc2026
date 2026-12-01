from collections import Counter
from math import prod
from pathlib import Path


def solution1(input_file: Path):
    all_lines = list(map(int, input_file.read_text().strip().splitlines()))
    return prod(n for n, _ in Counter(all_lines).most_common(3))


def solution2(input_file: Path):
    all_lines = list(map(int, input_file.read_text().strip().splitlines()))
    return prod(n for n, _ in Counter(all_lines).most_common()[-3:])


if __name__ == "__main__":
    input_file = Path(__file__).parent / "input1.txt"
    print(f"Day 1 - part 1: {solution1(input_file)}")
    print(f"Day 1 - part 2: {solution2(input_file)}")
