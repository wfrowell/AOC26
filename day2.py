enum = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5
}

# travel to any point: (6 + dest - cur) % 6

def part1(f):
    total = 0
    cur = enum['r']

    line = f.readline()

    for c in line:
        dest = enum[c]
        amt = (6 + (dest - cur)) % 6

        if amt == 0:
            total += 6
        else:
            total += amt

        cur = dest

        print(amt)

    print(total)


def part2(f):
    line = f.readline()

    s = sorted(line, key=(lambda x: (enum[x] + 6) % 7), reverse=True)

    print(s)

    # do part 1 again
    total = 0
    cur = enum['r']

    for c in s:
        dest = enum[c]
        amt = (6 + (dest - cur)) % 6

        if amt == 0:
            total += 6
        else:
            total += amt

        cur = dest

        print(amt)

    print(total)



if __name__ == '__main__':
    with open('input/day2.txt') as f:
        # part1(f)
        part2(f)