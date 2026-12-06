from functools import partial

def append(disp: int, A: int):
        x = disp

        x *= 10
        x += A
        x = int(x)

        return x

def mult(disp: int, A: int):
    x = disp

    x *= A
    x = int(x)

    return x

def divide(disp: int, A: int):
    x = disp

    x /= A
    x = int(x)

    return x

def rep(disp: int, A: int, B: int):
    x = disp

    s = str(x)

    s = s.replace(str(A), str(B))

    x = int(s)

    return x
    

def octd(disp: int):
    x = disp

    x = int(oct(x)[2:])

    return x

def bksp(disp: int):
    x = disp

    x /= 10
    x = int(x)

    return x

def parseButton(btn: str):
    try:
        int(btn[0])
        if len(btn) > 1:
            return partial(rep, A=int(btn[0]), B=int(btn[3]))
        else:
            return partial(append, A=int(btn[0]))
    except:
        if btn == 'oct':
            return octd
        elif btn == 'bksp':
            return bksp
        elif btn[0] == '*':
            return partial(mult, A=int(btn[1]))
        elif btn[0] == '/':
            return partial(divide, A=int(btn[1]))

    return None

def part1(f):
    resultsAtDepth:list = [set()]
    resultsSet: set = set()
    instructions: list(partial) = [parseButton(x[1:-1]) for x in f.readline().split()]

    # print(instructions[3])

    for i in range(3):
        if i == 0:
            for inst in instructions:
                x = inst(0)

                resultsAtDepth[i].add(x)
                resultsSet.add(x)
        else: 
            resultsAtDepth.insert(i, set())
            for disp in resultsAtDepth[i - 1]:
                for inst in instructions:

                    x = inst(disp)

                    # print(inst)
                    # print(x)
                    # print()
                    
                    resultsAtDepth[i].add(x)
                    resultsSet.add(x)

    print(resultsSet)
    print(sum(resultsSet))

            
def part2(f):
    resultsAtDepth:list = [set()]
    resultsSet: set = set()
    instructions: list(partial) = [parseButton(x[1:-1]) for x in f.readline().split()]

    # print(instructions[3])

    i = 0

    didUpdate = True

    while didUpdate:
        didUpdate = False
        if i == 0:
            for inst in instructions:
                x = inst(0)
                
                if x <= 9999 and not resultsSet.__contains__(x):
                    didUpdate = True

                    resultsAtDepth[i].add(x)
                    resultsSet.add(x)
        else: 
            resultsAtDepth.insert(i, set())
            for disp in resultsAtDepth[i - 1]:
                for inst in instructions:

                    x = inst(disp)

                    if x <= 9999 and not resultsSet.__contains__(x):
                        didUpdate = True

                        resultsAtDepth[i].add(x)
                        resultsSet.add(x)

        i += 1

    print(resultsSet)
    print(sum(resultsSet))

if __name__ == '__main__':
    with open('input/day5.txt') as f:
        part2(f)