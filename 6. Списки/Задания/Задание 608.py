def zeros(array, a):
    start = 0
    for i in range(a):
        if array[i] != 0:
            array[start] = array[i]
            start += 1
    while start < len(array):
        array[start] = 0
        start += 1
nums = list(map(int, input().split()))
N = len(nums)
zeros(nums, N)
print(*nums)