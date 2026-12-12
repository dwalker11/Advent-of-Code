with open('day2/input.txt') as file:
    reports = []
    for line in file:
        reports.append(line.split())

def check_report(report):
    curr, prev = int(report[1]), int(report[0])

    if curr > prev:
        return check_increasing(report)
    elif curr < prev:
        return check_decreasing(report)
    else:
        return False

def check_increasing(report):
    i = 0

    while i < len(report)-1:
        prev, curr = report[i], report[i+1]
        if int(curr) <= int(prev) or not in_range(curr, prev):
            return False

        i += 1

    return True

def check_decreasing(report):
    i = 0

    while i < len(report)-1:
        prev, curr = report[i], report[i+1]
        if int(curr) >= int(prev) or not in_range(curr, prev):
            return False

        i += 1

    return True

def in_range(curr_level, prev_level):
    diff = abs(int(curr_level) - int(prev_level))
    return 1 <= diff and diff < 4

if __name__ == "__main__":
    safe_count = 0

    for report in reports:
        if check_report(report):
            safe_count += 1

    print(safe_count)
