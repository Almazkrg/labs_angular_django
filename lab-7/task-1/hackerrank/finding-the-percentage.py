n = int(input())
student = []
for _ in range(n):
    a = input().split(" ")
    student.append(a)
m = input()
for i in student:
    if (i[0] == m):
        ans = 0
        j = 1
        while j!= len(i):
            ans += int(i[j])
            j += 1
        print(format(ans / (len(i) - 1), ".2f"))
        break 