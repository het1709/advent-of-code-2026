from pathlib import Path

from collections import Counter
import heapq

# Q1 A: https://adventofcode.com/2026/day/1#part1
# Q1 B: https://adventofcode.com/2026/day/1#part2
def main():
    script_dir = Path(__file__).resolve().parent

    counter = Counter()
    with open(script_dir / "input.txt", "r", encoding="utf-8") as file:
        for line in file:
            counter[int(line.strip())] += 1


    # part b asks for least common items so we use a min heap
    min_heap = []

    for num, count in counter.items():
        heapq.heappush(min_heap, (count, num))

    ans = 1
    for i in range(3):
        _, num = heapq.heappop(min_heap)
        ans *= num

    print(ans)

if __name__ == "__main__":
    main()
