def lca(graph, root, a, b):
    n = len(graph)
    parent = [-1] * n
    depth = [0] * n
    parent[root] = root
    stack = [root]

    while stack:
        node = stack.pop()
        for neighbor in graph[node]:
            if neighbor == parent[node]:
                continue
            parent[neighbor] = node
            depth[neighbor] = depth[node] + 1
            stack.append(neighbor)

    while depth[a] > depth[b]:
        a = parent[a]
    while depth[b] > depth[a]:
        b = parent[b]

    while a != b:
        a = parent[a]
        b = parent[b]

    return a


# Example: tree edges 0-1, 0-2, 1-3, 1-4
graph = [[1, 2], [0, 3, 4], [0], [1], [1]]
print(lca(graph, 0, 3, 4))  # 1