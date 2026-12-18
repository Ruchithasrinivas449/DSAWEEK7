class FenwickTree:
    def __init__(self, size):
        self.n = size
        self.tree = [0] * (size + 1)

    def add(self, index, value):
        """Add value at zero-based index."""
        index += 1
        while index <= self.n:
            self.tree[index] += value
            index += index & -index

    def prefix_sum(self, index):
        """Return the sum from index 0 through index, inclusive."""
        total = 0
        index += 1

        while index > 0:
            total += self.tree[index]
            index -= index & -index

        return total

    def range_sum(self, left, right):
        """Return the sum over the inclusive range [left, right]."""
        result = self.prefix_sum(right)
        if left > 0:
            result -= self.prefix_sum(left - 1)
        return result


# Example
fenwick = FenwickTree(5)
for index, value in enumerate([2, 1, 5, 3, 4]):
    fenwick.add(index, value)

print(fenwick.prefix_sum(2))  # 8
print(fenwick.range_sum(1, 3))  # 9