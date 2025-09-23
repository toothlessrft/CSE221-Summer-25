import sys
from collections import deque
input = sys.stdin.readline

def find(x):
    while x != parent[x]:
        parent[x] = parent[parent[x]]
        x = parent[x]
    return x

def unite(a, b):
    ra, rb = find(a), find(b)
    if ra == rb:
        return False
    if rank[ra] < rank[rb]:
        ra, rb = rb, ra
    parent[rb] = ra
    if rank[ra] == rank[rb]:
        rank[ra] += 1
    return True

def kruskal(n, edges, skip=None, force=None):
    global parent, rank
    parent = list(range(n + 1))
    rank = [0] * (n + 1)
    cost, chosen = 0, 0
    used = []
    if force is not None:
        u, v, w = force
        if unite(u, v):
            cost += w
            chosen += 1
            used.append(force)
    for e in edges:
        if skip is not None and e == skip:
            continue
        u, v, w = e
        if unite(u, v):
            cost += w
            chosen += 1
            used.append(e)
            if chosen == n - 1:
                break
    return (cost, used) if chosen == n - 1 else (None, None)

def second_mst(n, edges):
    edges.sort(key=lambda x: x[2])
    base_cost, mst_edges = kruskal(n, edges)
    if base_cost is None:
        return -1
    best2 = float("inf")
    for e in mst_edges:
        alt_cost, _ = kruskal(n, edges, skip=e)
        if alt_cost is not None and base_cost < alt_cost < best2:
            best2 = alt_cost
    adj = [[] for _ in range(n + 1)]
    for u, v, w in mst_edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    mx = [[0] * (n + 1) for _ in range(n + 1)]
    for s in range(1, n + 1):
        q = deque([s])
        seen = [False] * (n + 1)
        seen[s] = True
        parent = [0] * (n + 1)
        weight = [0] * (n + 1)
        while q:
            u = q.popleft()
            for v, w in adj[u]:
                if not seen[v]:
                    seen[v] = True
                    parent[v] = u
                    weight[v] = w
                    q.append(v)
        for t in range(1, n + 1):
            if t == s: 
                continue
            cur, mval = t, 0
            while cur != s:
                mval = max(mval, weight[cur])
                cur = parent[cur]
            mx[s][t] = mval
    mst_set = set(mst_edges) | {(v, u, w) for u, v, w in mst_edges}
    for u, v, w in edges:
        if (u, v, w) not in mst_set:
            add_cost = base_cost + w - mx[u][v]
            if add_cost > base_cost and add_cost < best2:
                best2 = add_cost
    return best2 if best2 != float("inf") else -1

n, m = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(m)]
print(second_mst(n, edges))
