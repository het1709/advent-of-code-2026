from pathlib import Path

# Q3 B: https://adventofcode.com/2026/day/3#part2

def explore_grid(row, col, grid):
    num_squares = 0

    num_rows = len(grid)
    num_cols = len(grid[0])

    # Find location of all potential top-right corners
    all_tr_cols = []
    for j in range(col+1, num_cols):
        if grid[row][j] == '#':
            all_tr_cols.append(j)

    for tr_col in all_tr_cols:
        dist = tr_col - col

        bl_row = row + dist
        br_col = tr_col

        if bl_row >= num_rows:
            continue

        # check bottom-left and bottom-right corners
        if grid[bl_row][col] == '#' and grid[bl_row][br_col] == '#':
            num_squares += 1

    # At this point all non-rotated squares have been handled
    # Now, [row, col] refers to the location of the "top" corner

    # Find all valid "left" corners
    left_corners = []
    for i in range(row+1, num_rows):
        for j in range(0, col):
            if grid[i][j] == '#':
                left_corners.append((i, j))

    for left_r, left_c in left_corners:
        r_delta = left_r - row
        c_delta = col - left_c

        # "right" corner
        right_r = row + c_delta
        right_c = col + r_delta

        if right_c >= num_cols or right_r >= num_rows:
            continue

        # "down" corner
        down_r = left_r + c_delta
        down_c = left_c + r_delta

        if down_c >= num_cols or down_r >= num_rows:
            continue

        if grid[right_r][right_c] == '#' and grid[down_r][down_c] == '#':
            num_squares += 1

    return num_squares

def main():
    script_dir = Path(__file__).resolve().parent

    grid = []
    with open(script_dir / "input.txt", "r", encoding="utf-8") as file:
        for line in file:
            grid.append(line.strip())


    assert len(grid) == len(grid[0]), "input must be a square grid"

    ans = 0
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == '#':
                ans += explore_grid(i, j, grid)

    print(ans)

if __name__ == '__main__':
    main()
