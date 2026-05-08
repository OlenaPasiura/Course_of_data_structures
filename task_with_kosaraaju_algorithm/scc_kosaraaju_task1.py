import sys
from collections import defaultdict

def main():
    filepath = "data_task1.R"

    graph = defaultdict(list)
    rev_graph = defaultdict(list)
    nodes = set()

    with open(filepath) as f:
        for line in f:
            parts = line.split()
            if len(parts) < 2:
                continue
            u, v = int(parts[0]), int(parts[1])
            graph[u].append(v)
            rev_graph[v].append(u)
            nodes.add(u)
            nodes.add(v)

    visited = set()
    order = []

    for start in nodes:
        if start in visited:
            continue
        stack = [(start, 0)]
        while stack:
            node, idx = stack.pop()
            if idx == 0:
                if node in visited:
                    continue
                visited.add(node)
                stack.append((node, 1))
                for nb in graph[node]:
                    if nb not in visited:
                        stack.append((nb, 0))
            else:
                order.append(node)

    visited2 = set()
    scc_sizes = []

    for start in reversed(order):
        if start in visited2:
            continue
        size = 0
        stack = [start]
        while stack:
            node = stack.pop()
            if node in visited2:
                continue
            visited2.add(node)
            size += 1
            for nb in rev_graph[node]:
                if nb not in visited2:
                    stack.append(nb)
        scc_sizes.append(size)

    scc_sizes.sort(reverse=True)
    top5 = scc_sizes[:5]
    while len(top5) < 5:
        top5.append(0)

    print(",".join(map(str, top5)))

main()
