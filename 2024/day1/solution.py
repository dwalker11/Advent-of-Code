# Solution
with open('day1/input.txt', 'r') as file:
    listA = []
    listB = []

    for line in file:
        l, r = line.split()
        listA.append(int(l))
        listB.append(int(r))

listA = sorted(listA)
listB = sorted(listB)

total = 0
for l, r in zip(listA, listB):
    total += abs(l - r)

print(total)

