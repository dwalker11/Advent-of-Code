from functools import reduce

with open('input.txt') as file:
    data = []
    for line in file:
        data.append(line)

target = "mul("

def process(input):
    sum = 0
    i = 0
    j = 1

    while j < len(input):
        l, r = 0, j - i
        target_slice = target[l:r]
        curr = input[i:j]

        if curr == target:
            result, pos = getProduct(input, j)
            sum += result
            j = pos
        elif curr == target_slice:
            j += 1
            continue

        i = j
        j = i + 1

    return sum

def getProduct(input, pos):
    num1, pos, ok = getNum(input, pos, ",")

    if not ok:
        return 0, pos

    num2, pos, ok = getNum(input, pos + 1, ")")

    if not ok:
        return 0, pos

    return num1 * num2, pos + 1

def getNum(input, pos, target):
    result = ""
    count = 0

    while count < 4:
        val = input[pos]

        if val == target and count > 0:
            return int(result), pos, True
        elif val.isdigit():
            result += val
        else:
            break

        count += 1
        pos += 1

    return 0, pos, False

if __name__ == "__main__":
    final_sum = reduce(lambda x, y: x + process(y), data, 0)
    print(final_sum)
