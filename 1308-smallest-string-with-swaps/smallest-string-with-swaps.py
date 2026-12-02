class Solution:
    def smallestStringWithSwaps(self, s, pairs):
        n = len(s)

        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a, b):
            ra = find(a)
            rb = find(b)

            if ra != rb:
                parent[rb] = ra

        # Connect all indices
        for a, b in pairs:
            union(a, b)

        # Group indices by their connected component
        groups = {}

        for i in range(n):
            root = find(i)

            if root not in groups:
                groups[root] = []

            groups[root].append(i)

        # Put sorted characters back into each group
        result = list(s)

        for indices in groups.values():
            chars = sorted(s[i] for i in indices)

            for i, char in zip(indices, chars):
                result[i] = char

        return ''.join(result)