N = int(input())
nums = list(map(int, input().split()))
R = int(input())
nums = nums[R:] + nums[:R]
print(*nums)