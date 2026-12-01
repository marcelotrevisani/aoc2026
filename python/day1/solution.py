from collections import Counter
from math import prod
from pathlib import Path


def solution1(input_file: Path):
    all_lines = list(map(int, input_file.read_text().strip().splitlines()))
    return prod(n for n, _ in Counter(all_lines).most_common(3))



if __name__ == "__main__":
    print(solution1(Path(__file__).parent / "input1.txt"))