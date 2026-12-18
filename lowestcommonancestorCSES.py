import sys


def main():
    input = sys.stdin.buffer.readline

    n, q = map(int, input().split())
    graph = [[] for _ in range(n)]

    for _ in range(n - 1):
        a, b = map(int, input().split())
        a -= 1
        b -= 1
        graph[a].append(b)
        graph[b].append(a)

    levels = n.bit_length()
    parent = [[0] * n for _ in range(levels)]
    depth = [0] * n

    # Root the tree at node 1 (index 0).
    order = [0]
    parent[0][0] = 0

    for node in order:
        for neighbor in graph[node]:
            if neighbor == parent[0][node]:
                continue
            parent[0][neighbor] = node
            depth[neighbor] = depth[node] + 1
            order.append(neighbor)

    # Build the binary lifting table.
    for bit in range(1, levels):
        previous = parent[bit - 1]
        current = parent[bit]
        for node in range(n):
            current[node] = previous[previous[node]]

    def lca(a, b):
        if depth[a] < depth[b]:
            a, b = b, a

        difference = depth[a] - depth[b]
        bit = 0
        while difference:
            if difference & 1:
                a = parent[bit][a]
            difference >>= 1
            bit += 1

        if a == b:
            return a

        for bit in range(levels - 1, -1, -1):
            if parent[bit][a] != parent[bit][b]:
                a = parent[bit][a]
                b = parent[bit][b]

        return parent[0][a]

    answers = []
    for _ in range(q):
        a, b = map(int, input().split())
        answers.append(str(lca(a - 1, b - 1) + 1))

    print("\n".join(answers))


if __name__ == "__main__":
    main()