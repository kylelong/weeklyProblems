def max_candies(pieces: list[int]) -> int:
    n = len(pieces)
    if n <= 2:
        return max(pieces)
    candies = [0] * n
    candies[0], candies[1] = pieces[0], max(pieces[0], pieces[1])

    for i in range(2, n):
        candies[i] = max(candies[i - 1], candies[i - 2] + pieces[i])
    
    return candies[n - 1]

assert(max_candies([2, 7, 9, 3, 1])) == 12
assert(max_candies([5, 1, 1, 5])) == 10
assert(max_candies([4])) == 4
assert(max_candies([3, 6])) == 6
