class LazySegmentTree:
    def __init__(self, values):
        self.n = len(values)
        self.tree = [0] * (4 * self.n)
        self.lazy = [0] * (4 * self.n)

        if self.n:
            self._build(values, 1, 0, self.n - 1)

    def _build(self, values, node, start, end):
        if start == end:
            self.tree[node] = values[start]
            return

        middle = (start + end) // 2
        self._build(values, 2 * node, start, middle)
        self._build(values, 2 * node + 1, middle + 1, end)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def _push(self, node, start, end):
        if self.lazy[node] == 0:
            return

        amount = self.lazy[node]
        self.tree[node] += amount * (end - start + 1)

        if start != end:
            self.lazy[2 * node] += amount
            self.lazy[2 * node + 1] += amount

        self.lazy[node] = 0

    def add(self, left, right, amount):
        """Add amount to every value in the inclusive range."""
        self._add(1, 0, self.n - 1, left, right, amount)

    def _add(self, node, start, end, left, right, amount):
        self._push(node, start, end)

        if right < start or end < left:
            return

        if left <= start and end <= right:
            self.lazy[node] += amount
            self._push(node, start, end)
            return

        middle = (start + end) // 2
        self._add(2 * node, start, middle, left, right, amount)
        self._add(2 * node + 1, middle + 1, end, left, right, amount)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, left, right):
        """Return the sum over the inclusive range."""
        return self._query(1, 0, self.n - 1, left, right)

    def _query(self, node, start, end, left, right):
        if right < start or end < left:
            return 0

        self._push(node, start, end)

        if left <= start and end <= right:
            return self.tree[node]

        middle = (start + end) // 2
        return (
            self._query(2 * node, start, middle, left, right)
            + self._query(2 * node + 1, middle + 1, end, left, right)
        )


# Example
tree = LazySegmentTree([1, 2, 3, 4])
tree.add(1, 3, 5)
print(tree.query(0, 3))  # 25