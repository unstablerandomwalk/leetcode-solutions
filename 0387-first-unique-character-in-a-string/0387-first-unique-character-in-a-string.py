from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        a = Counter(s)
        for i, c in enumerate(s):
            if a[c] == 1:
                return i
        return -1