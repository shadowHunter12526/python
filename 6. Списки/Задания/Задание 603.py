nums = list(map(int, input().split()))
s = nums[0]
for i in range(1,len(nums)):
    nums[i], s = s, nums[i]
nums[0] = s
print(nums)