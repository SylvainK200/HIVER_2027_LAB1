from typing import List, Tuple


def maxSum(profits: List[int]) -> Tuple[int, List[int]]:
    seen = set()
    total = 0
    largest = profits[0]

    for x in profits:
        if x > largest:
            largest = x
        if x > 0 and x not in seen:
            seen.add(x)
            total += x
    if seen:
        return total, list(seen)
    return largest, [largest]
