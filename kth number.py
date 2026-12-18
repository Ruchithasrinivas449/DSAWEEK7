import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    n, query_count = data[0], data[1]
    values = data[2:2 + n]

    queries = []
    index = 2 + n
    for _ in range(query_count):
        left, right, k = data[index:index + 3]
        queries.append((left, right, k))
        index += 3

    # Coordinate compression lets the tree store ranks instead of raw values.
    sorted_values = sorted(values)
    rank = {value: i for i, value in enumerate(sorted_values)}
    compressed = [rank[value] for value in values]
    value_count = len(sorted_values)

    left_child = [0]
    right_child = [0]
    count = [0]

    def insert(previous_root, start, end, value_rank):
        new_root = len(count)
        left_child.append(left_child[previous_root])
        right_child.append(right_child[previous_root])
        count.append(count[previous_root] + 1)

        if start != end:
            middle = (start + end) // 2
            if value_rank <= middle:
                new_left = insert(left_child[previous_root], start, middle, value_rank)
                left_child[new_root] = new_left
            else:
                new_right = insert(right_child[previous_root], middle + 1, end, value_rank)
                right_child[new_root] = new_right

        return new_root

    # roots[i] contains the frequency tree for the first i array values.
    roots = [0]
    for value_rank in compressed:
        roots.append(insert(roots[-1], 0, value_count - 1, value_rank))

    def kth_number(left_root, right_root, start, end, k):
        if start == end:
            return sorted_values[start]

        middle = (start + end) // 2
        left_count = (
            count[left_child[right_root]] - count[left_child[left_root]]
        )

        if k <= left_count:
            return kth_number(
                left_child[left_root],
                left_child[right_root],
                start,
                middle,
                k
            )

        return kth_number(
            right_child[left_root],
            right_child[right_root],
            middle + 1,
            end,
            k - left_count
        )

    answers = []
    for left, right, k in queries:
        # Input positions are 1-based. roots[left - 1] excludes values before left.
        answer = kth_number(
            roots[left - 1],
            roots[right],
            0,
            value_count - 1,
            k
        )
        answers.append(str(answer))

    print("\n".join(answers))


if __name__ == "__main__":
    main()