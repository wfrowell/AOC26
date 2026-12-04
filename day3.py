def part1(f):
    squares = 0

    lines = f.readlines()

    grid = [[c for c in line] for line in lines]
    size = len(grid)

    for i in range(size):
        line = grid[i]

        for j in range(size):
            char = line[j]

            if char == '#':
                for k in range(1, size - j):
                    if j + k < size and line[j + k] == '#':
                        # check down and diagonal
                        if (grid[i + k][j] == '#' and grid[i + k][j + k] == '#'):
                            squares += 1

    print(squares)


def part2(f):
    squares = 0

    lines = f.readlines()

    grid = [[c for c in line] for line in lines]
    size = len(grid)

    for i in range(size):
        for j in range(size):
            if grid[i][j] == '#':

                # determines line offset for rotated squares
                for l in range(j + 1):
                    for k in range(1, size - j):
                        # could reduce this check by limiting range to furthest down possible square for current line offset/angle
                        if i + l + k < size and grid[i + l][j + k] == '#':
                            if grid[i + l + k][j + (k - l)] == '#' and grid[i + k][j - l] == '#':
                                squares += 1

    print(squares)

        



if __name__ == '__main__':
    with open('input/day3.txt') as f:
        part2(f)