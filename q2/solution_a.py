from pathlib import Path


# Q2 A: https://adventofcode.com/2026/day/2#part1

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
    start = 'r'
    dist = 0
    with open(script_dir / 'input.txt', 'r', encoding='utf-8') as file:
        while True:
            end = file.read(1)
            if not end:
                # EOF
                break
            if end == '\n':
                continue
            dist += get_dist(start, end)
            start = end

    print(dist)

if __name__ == '__main__':
    main()
