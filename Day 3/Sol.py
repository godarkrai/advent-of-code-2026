from time import perf_counter

with open( 'Input.txt' ) as f:
    grid = f.read().splitlines()

ROWS = len(grid)
COLS = len(grid[0])
squares = 0
for row in range(ROWS):
    for col in range(COLS):
        if grid[row][col] == '#':
            # check diagonal down and right if you can find a #, if you can then check its left and up
            bottom, right = row + 1, col + 1
            while bottom < ROWS and right < COLS:
                if grid[bottom][right] == grid[bottom][col] == grid[row][right] == '#':
                    squares += 1
                bottom += 1
                right += 1
print(squares)

# Part 2, rotate the step between the two #
start = perf_counter()
squares = 0
for row in range( ROWS ):
    for col in range( COLS ):
        if grid[row][col] != '#':
            continue
        for r2 in range(row, ROWS):
            for c2 in range(col+1, COLS):
                if grid[r2][c2] == '#':
                    step = (r2-row, c2-col)
                    turned_step = (step[1], -step[0])
                    new_hash1 = (row+turned_step[0], col+turned_step[1])
                    new_hash2 = (r2+turned_step[0], c2+turned_step[1])
                    if 0 <= new_hash1[0] < ROWS and 0 <= new_hash1[1] < COLS and \
                    0 <= new_hash2[0] < ROWS and 0 <= new_hash2[1] < COLS:
                        if grid[new_hash1[0]][new_hash1[1]] == grid[new_hash2[0]][new_hash2[1]] == '#':
                            squares += 1
elapsed = perf_counter() - start
print(squares)
print(f"Part 2: {elapsed:.4f} seconds")