class HeavyLightDecomposition:
    def __init__(self, graph, root=0):
        n = len(graph)
        self.parent = [-1] * n
        self.depth = [0] * n
        self.size = [1] * n
        self.heavy = [-1] * n

        order = [root]
        self.parent[root] = root

        # Find parents and depths
        for node in order:
            for child in graph[node]:
                if child == self.parent[node]:
                    continue
                self.parent[child] = node
                self.depth[child] = self.depth[node] + 1
                order.append(child)

        # Compute subtree sizes and heavy children
        for node in reversed(order):
            largest_size = 0
            for child in graph[node]:
                if self.parent[child] == node:
                    self.size[node] += self.size[child]
                    if self.size[child] > largest_size:
                        largest_size = self.size[child]
                        self.heavy[node] = child

        # Assign each node a chain head and array position
        self.head = [0] * n
        self.position = [0] * n
        current_position = 0
        stack = [(root, root)]

        while stack:
            node, chain_head = stack.pop()
            self.head[node] = chain_head
            self.position[node] = current_position
            current_position += 1

            for child in graph[node]:
                if self.parent[child] == node and child != self.heavy[node]:
                    stack.append((child, child))

            if self.heavy[node] != -1:
                stack.append((self.heavy[node], chain_head))

    def path_segments(self, a, b):
        """Yield inclusive ranges covering the path from a to b."""
        while self.head[a] != self.head[b]:
            if self.depth[self.head[a]] < self.depth[self.head[b]]:
                a, b = b, a

            yield self.position[self.head[a]], self.position[a]
            a = self.parent[self.head[a]]

        left = min(self.position[a], self.position[b])
        right = max(self.position[a], self.position[b])
        yield left, right


# Example
graph = [[1, 2], [0, 3, 4], [0], [1], [1]]
hld = HeavyLightDecomposition(graph)
print(list(hld.path_segments(3, 2)))