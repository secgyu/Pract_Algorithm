import sys
input = sys.stdin.readline


n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]
for i in range(n):
    div = arr[i][i]
    for j in range(i, n + 1, 1):
        arr[i][j] /= div
    for j in range(n):
        if i==j:continue
        div = arr[j][i]
        for k in range(n+1):
            arr[j][k] -= arr[i][k]*div
for i in range(n):
    print("{:.0f}".format(arr[i][n]),end=' ')