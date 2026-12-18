import sys


def main():
    input = sys.stdin.buffer.readline

    n, q = map(int, input().split())
    values = list(map(int, input().split()))

    graph = [[] for _ in range(n)]
    for _ in range(n - 1):
        a, b = map(int, input().split())
        a -= 1
        b -= 1
        graph[a].append(b)
        graph[b].append(a)

    parent = [-1] * n
    depth = [0] * n
    size = [1] * n
    heavy = [-1] * n

    # Find parents and depths.
    order = [0]
    parent[0] = 0

    for node in order:
        for neighbor in graph[node]:
            if neighbor == parent[node]:
                continue
            parent[neighbor] = node
            depth[neighbor] = depth[node] + 1
            order.append(neighbor)

    # Find subtree sizes and each node's heavy child.
    for node in reversed(order):
        largest_child_size = 0
        for child in graph[node]:
            if parent[child] == node:
                size[node] += size[child]
                if size[child] > largest_child_size:
                    largest_child_size = size[child]
                    heavy[node] = child

    # Assign chain heads and positions in the base array.
    head = [0] * n
    position = [0] * n
    base = [0] * n
    next_position = 0
    stack = [(0, 0)]

    while stack:
        node, chain_head = stack.pop()
        head[node] = chain_head
        position[node] = next_position
        base[next_position] = values[node]
        next_position += 1

        for child in graph[node]:
            if parent[child] == node and child != heavy[node]:
                stack.append((child, child))

        if heavy[node] != -1:
            stack.append((heavy[node], chain_head))

    # Iterative segment tree for range maximum queries.
    tree_size = 1
    while tree_size < n:
        tree_size *= 2

    segment_tree = [0] * (2 * tree_size)
    for i, value in enumerate(base):
        segment_tree[tree_size + i] = value

    for i in range(tree_size - 1, 0, -1):
        segment_tree[i] = max(segment_tree[2 * i], segment_tree[2 * i + 1])

    def update(index, value):
        index += tree_size
        segment_tree[index] = value
        index //= 2

        while index:
            segment_tree[index] = max(
                segment_tree[2 * index],
                segment_tree[2 * index + 1]
            )
            index //= 2

    def range_max(left, right):
        result = 0
        left += tree_size
        right += tree_size

        while left <= right:
            if left & 1:
                result = max(result, segment_tree[left])
                left += 1
            if not (right & 1):
                result = max(result, segment_tree[right])
                right -= 1
            left //= 2
            right //= 2

        return result

    def path_max(a, b):
        result = 0

        while head[a] != head[b]:
            if depth[head[a]] < depth[head[b]]:
                a, b = b, a
            result = max(result, range_max(position[head[a]], position[a]))
            a = parent[head[a]]

        left = min(position[a], position[b])
        right = max(position[a], position[b])
        return max(result, range_max(left, right))

    answers = []

    for _ in range(q):
        query = list(map(int, input().split()))

        if query[0] == 1:
            node = query[1] - 1
            new_value = query[2]
            update(position[node], new_value)
        else:
            a = query[1] - 1
            b = query[2] - 1
            answers.append(str(path_max(a, b)))

    # CSES expects all answers on one line.
    print(" ".join(answers))


if __name__ == "__main__":
    main()