from typing import List, Tuple


def maxSum(profits: List[int]) -> Tuple[int, List[int]]:
    if not profits:
        raise ValueError("Profits doit contenir au moins un élément")
    selected = []
    total = 0
    largest = profits[0]

    for x in profits:
        if x > largest:
            largest = x
        if x > 0 and x not in selected:
            selected.append(x)
            total += x

    if selected:
        return total, selected
    return largest, [largest]
