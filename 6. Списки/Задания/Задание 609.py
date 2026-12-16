"""def sum_digits(x):
    s = 0
    while x:
        s += x % 10
        x //= 10
    return s
N = int(input())
nums = list(map(int, input().split()))
nums.sort(key = sum_digits, reverse = True)
print(*nums)"""
list(str(13))
print(sum(map(int, list(str(13)))))
