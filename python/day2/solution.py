from collections import deque
from pathlib import Path


def solution1(input_str: str) -> int:
    q = deque("roygbv")
    result = 0
    for w in input_str:
        idx = q.index(w)
        if idx == 0:
            result += len(q)
        else:
            result += idx
            q.rotate(-idx)
    return result

if __name__ == "__main__":
    str_input = (Path(__file__).parent / "input1.txt").read_text().strip()
    print(f"Day 2 - part 1: {solution1(str_input)}")
