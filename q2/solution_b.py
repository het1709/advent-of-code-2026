from pathlib import Path
from collections import Counter


# Q2 B: https://adventofcode.com/2026/day/2#part2

def get_dist(start, end):
    waypoint_map = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5
    }

    if start == end:
        return 6
    dist = waypoint_map[end] - waypoint_map[start]

    if dist < 0:
        return 6 + dist
    else:
        return dist

def main():
    script_dir = Path(__file__).resolve().parent
    counts = Counter()
    with open(script_dir / 'input.txt', 'r', encoding='utf-8') as file:
        while True:
            char = file.read(1)
            counts[char] += 1
            if not char:
                # EOF
                break
            if char == '\n':
                continue

    priority = 'rvbgyo'
    start = 'r'
    dist = 0
    for end in priority:
        if counts[end] == 0:
            continue
        count = counts[end]
        dist += get_dist(start, end)
        count -= 1
        dist += 6 * count
        start = end
    print(dist)


if __name__ == '__main__':
    main()
