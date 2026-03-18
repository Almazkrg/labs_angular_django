if __name__ == '__main__':
    ans = []
    
    for _ in range(int(input())):
        name = input()
        score = float(input())
        ans.append([score, name])

    ans.sort()
    a = ans[0][0]

    for i in ans:
        if i[0] == a:
            continue
        else:
            second = i[0]
            break

    for i in ans:
        if i[0] == second:
            print(i[1])