class PersistentSegmentTree:
    def __init__(self, values):
        self.n = len(values)
        self.left_child = []
        self.right_child = []
        self.total = []

        self.roots = [self._build(values, 0, self.n - 1)]

    def _new_node(self, left, right, total):
        self.left_child.append(left)
        self.right_child.append(right)
        self.total.append(total)
        return len(self.total) - 1

    def _build(self, values, start, end):
        if start == end:
            return self._new_node(-1, -1, values[start])

        middle = (start + end) // 2
        left = self._build(values, start, middle)
        right = self._build(values, middle + 1, end)
        return self._new_node(left, right, self.total[left] + self.total[right])

    def update(self, version, index, value):
        """Create a new version with values[index] set to value."""
        new_root = self._update(
            self.roots[version], 0, self.n - 1, index, value
        )
        self.roots.append(new_root)
        return len(self.roots) - 1

    def _update(self, node, start, end, index, value):
        if start == end:
            return self._new_node(-1, -1, value)

        middle = (start + end) // 2
        left = self.left_child[node]
        right = self.right_child[node]

        if index <= middle:
            left = self._update(left, start, middle, index, value)
        else:
            right = self._update(right, middle + 1, end, index, value)

        return self._new_node(left, right, self.total[left] + self.total[right])

    def query(self, version, left, right):
        """Return the sum on [left, right] in the selected version."""
        return self._query(
            self.roots[version], 0, self.n - 1, left, right
        )

    def _query(self, node, start, end, left, right):
        if right < start or end < left:
            return 0

        if left <= start and end <= right:
            return self.total[node]

        middle = (start + end) // 2
        return (
            self._query(
                self.left_child[node], start, middle, left, right
            )
            + self._query(
                self.right_child[node], middle + 1, end, left, right
            )
        )


# Example
tree = PersistentSegmentTree([2, 1, 5, 3])
new_version = tree.update(0, 2, 4)
print(tree.query(0, 0, 3))          # 11, original version
print(tree.query(new_version, 0, 3))  # 10, updated version
