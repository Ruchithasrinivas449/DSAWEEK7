def euler_tour(graph, root=0):
    n = len(graph)
    parent = [-1] * n
    tin = [0] * n
    tout = [0] * n
    order = []

    timer = 0
    stack = [(root, -1, False)]

    while stack:
        node, par, exiting = stack.pop()

        if exiting:
            tout[node] = timer
            continue

        parent[node] = par
        tin[node] = timer
        order.append(node)
        timer += 1

        stack.append((node, par, True))
        for child in reversed(graph[node]):
            if child != par:
                stack.append((child, node, False))

    return tin, tout, order


# Example
graph = [[1, 2], [0, 3, 4], [0], [1], [1]]
tin, tout, order = euler_tour(graph)
print(order)
print("Subtree of node 1:", order[tin[1]:tout[1]])