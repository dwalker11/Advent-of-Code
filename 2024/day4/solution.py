with open('input.txt') as file:
    data = file.read()
    two_dimensional_array = [list(line) for line in data.strip().split('\n')]


input = [
    ['M', 'M', 'M', 'S', 'X', 'X', 'M', 'A', 'S', 'M'],
    ['M', 'S', 'A', 'M', 'X', 'M', 'S', 'M', 'S', 'A'],
    ['A', 'M', 'X', 'S', 'X', 'M', 'A', 'A', 'M', 'M'],
    ['M', 'S', 'A', 'M', 'A', 'S', 'M', 'S', 'M', 'X'],
    ['X', 'M', 'A', 'S', 'A', 'M', 'X', 'A', 'M', 'M'],
    ['X', 'X', 'A', 'M', 'M', 'X', 'X', 'A', 'M', 'A'],
    ['S', 'M', 'S', 'M', 'S', 'A', 'S', 'X', 'S', 'S'],
    ['S', 'A', 'X', 'A', 'M', 'A', 'S', 'A', 'A', 'A'],
    ['M', 'A', 'M', 'M', 'M', 'X', 'M', 'M', 'M', 'M'],
    ['M', 'X', 'M', 'X', 'A', 'X', 'M', 'A', 'S', 'X'],
]
input = two_dimensional_array
target = "XMAS"

def U(x, y):
    for i in range(4):
        if input[x][y-i] != target[i]:
            return 0

    return 1

def D(x, y):
    for i in range(4):
        if input[x][y+i] != target[i]:
            return 0

    return 1

def L(x, y):
    for i in range(4):
        if input[x-i][y] != target[i]:
            return 0

    return 1

def R(x, y):
    for i in range(4):
        if input[x+i][y] != target[i]:
            return 0

    return 1

def UL(x, y):
    for i in range(4):
        if input[x-i][y-i] != target[i]:
            return 0

    return 1

def UR(x, y):
    for i in range(4):
        if input[x+i][y-i] != target[i]:
            return 0

    return 1

def LL(x, y):
    for i in range(4):
        if input[x-i][y+i] != target[i]:
            return 0

    return 1

def LR(x, y):
    for i in range(4):
        if input[x+i][y+i] != target[i]:
            return 0

    return 1

if __name__ == "__main__":
    sum = 0

    upper_limit = 0 + 2
    lower_limit = (len(input) - 1) - 2
    left_limit = upper_limit
    right_limit = lower_limit

    l = len(input)

    for x in range(l):
        for y in range(l):
            if y > upper_limit:
                sum += U(x, y)
            if y < lower_limit:
                sum += D(x, y)
            if x > left_limit:
                sum += L(x, y)
            if x < right_limit:
                sum += R(x, y)
            if x > left_limit and y > upper_limit:
                sum += UL(x, y)
            if x < right_limit and y > upper_limit:
                sum += UR(x, y)
            if x > left_limit and y < lower_limit:
                sum += LL(x, y)
            if x < right_limit and y < lower_limit:
                sum += LR(x, y)

    print(sum)
