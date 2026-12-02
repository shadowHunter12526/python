nums = list(map(int, input().split()))
max_pos = nums.index(max(nums))
min_pos = nums[::-1].index(min(nums))
nums[max_pos], nums[-min_pos - 1] = nums[-min_pos - 1], nums[max_pos]
print(nums)