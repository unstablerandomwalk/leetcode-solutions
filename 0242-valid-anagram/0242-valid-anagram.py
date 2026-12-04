class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        d = {}
        for a, b in zip(s, t):
            d[a] = d.get(a, 0) + 1
            d[b] = d.get(b, 0) - 1
        return all(v == 0 for v in d.values())