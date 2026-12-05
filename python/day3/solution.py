from pathlib import Path
from itertools import combinations


def solution1(input_list: list[str]) -> int:
    result = 0
    for idx_l, l in enumerate(input_list[:-1]):
        c_idx = [i for i, c in enumerate(l) if c == "#"]
        if len(c_idx) < 2:
            continue
        for pair in combinations(c_idx, 2):
            try:
                dist = pair[1] - pair[0]
                line_next = idx_l + dist
                if input_list[line_next][pair[0]] == "#" and input_list[line_next][pair[1]] == "#":
                    result += 1
            except IndexError:
                pass
    return result


def solution2(input_list: list[str]) -> int:
    points = []
    for idx_l, l in enumerate(input_list):
        points.extend([(idx_l, i) for i, c in enumerate(l)  if c == "#"])

    count = 0
    for (x1, y1) in points:
        for (x2, y2) in points:
            if (x1, y1) == (x2, y2):
                continue
            dx, dy = x2 - x1, y2 - y1
            if (x2 - dy, y2 + dx) in points and (x1 - dy, y1 + dx) in points:
                count += 1

    return count // 4


if __name__ == "__main__":
    str_input = (Path(__file__).parent / "input1.txt").read_text().strip().splitlines()
    print(f"Day 3 - part 1: {solution1(str_input)}")
    print(f"Day 3 - part 1: {solution2(str_input)}")
