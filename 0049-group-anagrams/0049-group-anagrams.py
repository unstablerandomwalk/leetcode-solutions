class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        h = {}
        for i in strs:
            key = tuple(sorted(i))
            if key in h:
                h[key].append(i)
            else:
                h[key] = [i]
        return list(h.values())
