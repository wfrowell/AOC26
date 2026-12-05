def unique(lis):
    seen = []
    for e in lis:
        if e in seen:
            return False
        else:
            seen.append(e)

    return True

def part1(f):
    total = 0

    for line in f.readlines():
        line = line.strip()
        length = len(line)

        for i in range(1, length + 1):
            modChars:dict = {}

            valid = True

            for n in range(length):
                # check if mod i is a valid char
                if modChars.get(n % i) is None or modChars[n % i] == line[n] or modChars[n % i] == '?':
                    modChars[n % i] = line[n]
                elif line[n] == '?':
                    pass
                else:
                    valid = False
                    break

            if valid:
                total += i
                print(modChars)
                break


    print()
    print(total)


#
# No part 2 - i just changed the input.
# input/day4.txt is original input.
#



if __name__ == "__main__":
    with open('input/day4.txt') as f:
        part1(f)