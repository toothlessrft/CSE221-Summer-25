import sys
input = sys.stdin.readline

def get_root(a):
    while a != link[a]:
        link[a] = link[link[a]]
        a = link[a]
    return a

def connect(a, b):
    ra, rb = get_root(a), get_root(b)
    if ra == rb:
        return False
    if weight[ra] < weight[rb]:
        ra, rb = rb, ra
    link[rb] = ra
    weight[ra] += weight[rb]
    return True

n, m = map(int, input().split())
roads = [tuple(map(int, input().split())) for _ in range(m)]
roads.sort(key=lambda x: x[2])

link = list(range(n + 1))
weight = [1] * (n + 1)

ans = 0
for u, v, w in roads:
    if connect(u, v):
        ans += w

print(ans)
