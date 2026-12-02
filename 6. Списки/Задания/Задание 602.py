line = list(map(int, input().split()))
x = int(input())
pos = 1
for n in line:
    if n >= x:
        pos += 1
    else:
        break
print(pos)
