def firstFrost(t, d):
    n, res = len(t), []
    for i, s in enumerate(t):
        for j in range(i + 1, n):
            if s - t[j] >= d:
                res.append(j - i)
                break
        else:
            res.append(0)
    return res
        
assert firstFrost([70, 68, 72, 60, 65, 55], 5) == [3, 2, 1, 2, 1, 0]
assert firstFrost([50, 49, 48], 5) == [0, 0, 0]
assert firstFrost([40, 30, 45, 20], 10) == [1, 2, 1, 0]