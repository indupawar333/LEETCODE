
class Solution:
    def matchReplacement(self, s, sub, mappings):

        mapping = {}

        for old, new in mappings:
            if old not in mapping:
                mapping[old] = set()

            mapping[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):

                if sub[j] == s[i + j]:
                    continue

                if s[i + j] not in mapping.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
