from typing import List, Tuple


def maxSum(profits: List[int]) -> Tuple[int, List[int]]:
    seen = set()
    selected = []
    total = 0
    largest = profits[0]

    for x in profits:
        if x > largest:
            largest = x
        if x > 0 and x not in seen:
            seen.add(x)
            selected.append(x)
            total += x

    if selected:
        return total, selected
    return largest, [largest]
