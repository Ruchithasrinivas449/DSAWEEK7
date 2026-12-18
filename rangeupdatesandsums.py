import sys


def main():
    input = sys.stdin.buffer.readline

    n, q = map(int, input().split())
    values = list(map(int, input().split()))

    tree = [0] * (4 * n)
    lazy_add = [0] * (4 * n)
    lazy_set = [None] * (4 * n)

    def build(node, start, end):
        if start == end:
            tree[node] = values[start]
            return

        middle = (start + end) // 2
        build(2 * node, start, middle)
        build(2 * node + 1, middle + 1, end)
        tree[node] = tree[2 * node] + tree[2 * node + 1]

    def apply_set(node, start, end, value):
        tree[node] = (end - start + 1) * value
        lazy_set[node] = value
        lazy_add[node] = 0

    def apply_add(node, start, end, value):
        tree[node] += (end - start + 1) * value
        if lazy_set[node] is not None:
            lazy_set[node] += value
        else:
            lazy_add[node] += value

    def push(node, start, end):
        if start == end:
            return

        middle = (start + end) // 2
        left_child = 2 * node
        right_child = left_child + 1

        if lazy_set[node] is not None:
            value = lazy_set[node]
            apply_set(left_child, start, middle, value)
            apply_set(right_child, middle + 1, end, value)
            lazy_set[node] = None

        if lazy_add[node] != 0:
            value = lazy_add[node]
            apply_add(left_child, start, middle, value)
            apply_add(right_child, middle + 1, end, value)
            lazy_add[node] = 0

    def update(node, start, end, left, right, value, is_set):
        if right < start or end < left:
            return

        if left <= start and end <= right:
            if is_set:
                apply_set(node, start, end, value)
            else:
                apply_add(node, start, end, value)
            return

        push(node, start, end)
        middle = (start + end) // 2

        update(2 * node, start, middle, left, right, value, is_set)
        update(2 * node + 1, middle + 1, end, left, right, value, is_set)
        tree[node] = tree[2 * node] + tree[2 * node + 1]

    def query(node, start, end, left, right):
        if right < start or end < left:
            return 0

        if left <= start and end <= right:
            return tree[node]

        push(node, start, end)
        middle = (start + end) // 2

        return (
            query(2 * node, start, middle, left, right)
            + query(2 * node + 1, middle + 1, end, left, right)
        )

    build(1, 0, n - 1)
    answers = []

    for _ in range(q):
        query_data = list(map(int, input().split()))
        kind, left, right = query_data[0], query_data[1] - 1, query_data[2] - 1

        if kind == 1:
            add_value = query_data[3]
            update(1, 0, n - 1, left, right, add_value, False)
        elif kind == 2:
            set_value = query_data[3]
            update(1, 0, n - 1, left, right, set_value, True)
        else:
            answers.append(str(query(1, 0, n - 1, left, right)))

    print("\n".join(answers))


if __name__ == "__main__":
    main()