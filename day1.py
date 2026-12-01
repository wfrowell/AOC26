
def part1(f: TextIOWrapper):
    nums = {}
    
    for line in f:
        line = line.strip()

        if nums.get(line) is None:
            nums[line] = 1
        else:
            nums[line] += 1

    sortedKeys = sorted(nums.keys(), key=(lambda x: nums[x]), reverse=True)

    print(sortedKeys)
    print(int(sortedKeys[0]) * int(sortedKeys[1]) * int(sortedKeys[2]))


def part2(f: TextIOWrapper):
    nums = {}
    
    for line in f:
        line = line.strip()

        if nums.get(line) is None:
            nums[line] = 1
        else:
            nums[line] += 1

    sortedKeys = sorted(nums.keys(), key=(lambda x: nums[x]), reverse=False)

    print(sortedKeys)
    print(int(sortedKeys[0]) * int(sortedKeys[1]) * int(sortedKeys[2]))


if __name__ == "__main__":
    with open("input/day1.txt") as f:
        part1(f)
        # part2(f)