N = int(input())
nums = list(map(int, input().split()))
K, M = map(int, input().split())
print(*nums[:K-1], *nums[M-1:K-2:-1], *nums[M:N])