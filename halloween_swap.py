def halloweenSwap(costumes):
    visited = set()
    swaps = 0

    for i in range(len(costumes)):
        curr = i
        cycle_length = 0

        while curr not in visited:
            visited.add(curr)
            curr = costumes[curr]
            cycle_length += 1

        if cycle_length:
            swaps += cycle_length - 1
    return swaps
    
assert halloweenSwap([0, 1, 2, 3]) == 0
assert halloweenSwap([1, 2, 0]) == 2
assert halloweenSwap([4, 3, 2, 1, 0]) == 2
assert halloweenSwap([2, 3, 4, 0, 1]) == 4
