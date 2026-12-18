class SegmentTree:
    def __init__(self, values):
        self.n = len(values)
        self.tree = [0] * (2 * self.n)

        for i, value in enumerate(values):
            self.tree[self.n + i] = value

        for i in range(self.n - 1, 0, -1):
            self.tree[i] = self.tree[2 * i] + self.tree[2 * i + 1]

    def update(self, index, value):
        """Set values[index] to value."""
        pos = index + self.n
        self.tree[pos] = value

        pos //= 2
        while pos:
            self.tree[pos] = self.tree[2 * pos] + self.tree[2 * pos + 1]
            pos //= 2

    def query(self, left, right):
        """Return the sum over the inclusive range [left, right]."""
        left += self.n
        right += self.n
        total = 0

        while left <= right:
            if left % 2 == 1:
                total += self.tree[left]
                left += 1
            if right % 2 == 0:
                total += self.tree[right]
                right -= 1
            left //= 2
            right //= 2

        return total


# Example
tree = SegmentTree([2, 1, 5, 3])
print(tree.query(1, 3))  # 9
tree.update(2, 4)
print(tree.query(1, 3))  # 8