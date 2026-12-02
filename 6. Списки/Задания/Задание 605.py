N = int(input())
reverse = list(map(int, input().split()))
for i in range(N//4):
    reverse[i], reverse[N//2 - 1 - i] = reverse[N//2 - 1 - i], reverse[i]
for j in range(N//4):
    reverse[N//2 + j], reverse[N-1-j] = reverse[N-1-j], reverse[N//2 + j]
print(reverse)