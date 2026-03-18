a1 = int(input())
ar1 = list(map(int, input().split()))
a2 = int(input())
ar2 = list(map(int, input().split()))
ans = ar1 + ar2
ans.sort()
for i in ans:
    if (ans.count(i) > 1):
        continue
    else:
        print(i)
#print(*sorted(ans), sep = "\n")