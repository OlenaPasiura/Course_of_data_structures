INF = 1000000

graph = {}
with open('deihstra_data.txt') as f:
    for line in f:
        parts = line.strip().split()
        if not parts:
            continue
        u = int(parts[0])
        graph[u] = []
        for pair in parts[1:]:
            v, w = pair.split(',')
            graph[u].append((int(v), int(w)))

dist = {v: INF for v in graph}
dist[1] = 0
visited = set()

for _ in range(len(graph)):
    u = None
    for v in graph:
        if v not in visited:
            if u is None or dist[v] < dist[u]:
                u = v
    if u is None or dist[u] == INF:
        break
    visited.add(u)
    for v, w in graph[u]:
        if dist[u] + w < dist[v]:
            dist[v] = dist[u] + w

targets = [7, 37, 59, 82, 99, 115, 133, 165, 188, 197]
result = ",".join(str(dist[v]) for v in targets)
print(result)
