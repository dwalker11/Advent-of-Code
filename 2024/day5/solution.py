from pprint import pprint
from math import ceil

a = """
47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13
"""
rules = a.strip().split()

b = """
75,47,61,53,29
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47
"""
page_updates = b.strip().split()

# with open("input.txt") as file:
#     for line in file:
#         # if line is empty then start populating the next set of values
#         pass

def process_page_update(update):
    values = update.split(",")
    dict = {page:idx for idx, page in enumerate(values)}

    for rule in rules:
        l, r = rule.split("|")

        if (l not in dict or r not in dict):
            continue
        if not (dict[l] < dict[r]):
            return False

    return True

def get_middle_update(update):
    values = update.split(",")
    idx = ceil(len(values) / 2) - 1
    value = values[idx]
    return int(value)

if __name__ == "__main__":
    sum = 0
    for page_update in page_updates:
        if not process_page_update(page_update):
            continue
        sum += get_middle_update(page_update)

    print(sum)

