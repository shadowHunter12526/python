N = int(input())
reverse = list(map(int, input().split()))
reverse = reverse[:N//2][::-1] + reverse[N//2:][::-1]
print(reverse)