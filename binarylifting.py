class BinaryLifting:
    def __init__(self, graph, root=0):
        n = len(graph)
        self.depth = [0] * n
        levels = max(1, n.bit_length())
        self.up = [[root] * n for _ in range(levels)]

        parent = [-1] * n
        parent[root] = root
        stack = [root]

        while stack:
            node = stack.pop()
            self.up[0][node] = parent[node]

            for neighbor in graph[node]:
                if neighbor == parent[node]:
                    continue
                parent[neighbor] = node
                self.depth[neighbor] = self.depth[node] + 1
                stack.append(neighbor)

        for bit in range(1, levels):
            for node in range(n):
                middle = self.up[bit - 1][node]
                self.up[bit][node] = self.up[bit - 1][middle]

    def kth_ancestor(self, node, k):
        bit = 0
        while k:
            if k & 1:
                node = self.up[bit][node]
            k >>= 1
            bit += 1
        return node

    def lca(self, a, b):
        if self.depth[a] < self.depth[b]:
            a, b = b, a

        a = self.kth_ancestor(a, self.depth[a] - self.depth[b])
        if a == b:
            return a

        for bit in range(len(self.up) - 1, -1, -1):
            if self.up[bit][a] != self.up[bit][b]:
                a = self.up[bit][a]
                b = self.up[bit][b]

        return self.up[0][a]


# Example
graph = [[1, 2], [0, 3, 4], [0], [1], [1]]
tree = BinaryLifting(graph)
print(tree.lca(3, 4))           # 1
print(tree.kth_ancestor(3, 2))  # 0