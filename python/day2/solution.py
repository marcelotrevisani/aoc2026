from collections import deque, Counter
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


def solution2(input_str: str) -> int:
    count_char = Counter(input_str)
    q = deque("roygbv")
    result = 0
    while count_char:
        if q[0] in count_char:
            result += 6 * count_char.pop(q[0])
        else:
            idx = max([q.index(c) for c in count_char.keys()])
            c = q[idx]
            count_char[c] -= 1
            result += idx
            q.rotate(-idx)
    return result


if __name__ == "__main__":
    str_input = (Path(__file__).parent / "input1.txt").read_text().strip()
    print(f"Day 2 - part 1: {solution1(str_input)}")
    print(f"Day 2  - part 2: {solution2(str_input)}")
