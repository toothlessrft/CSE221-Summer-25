import sys
def get_root(node):
    while node != parent[node]:
        parent[node] = parent[parent[node]]
        node = parent[node]
    return node

def merge(u, v):
    ru, rv = get_root(u), get_root(v)
    if ru != rv:
        if group_size[ru] < group_size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        group_size[ru] += group_size[rv]
    return group_size[ru]

n, k = map(int, sys.stdin.readline().split())
parent = list(range(n + 1))
group_size = [1] * (n + 1)

out = []
for _ in range(k):
    x, y = map(int, sys.stdin.readline().split())
    out.append(str(merge(x, y)))

sys.stdout.write("\n".join(out))
