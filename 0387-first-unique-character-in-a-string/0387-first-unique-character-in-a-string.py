from collections import Counter
class Solution:
    def firstUniqChar(self, s: str) -> int:
        a = Counter(s)
        non_repeating = []
        for i in a:
            if a[i] == 1:
                non_repeating.append(i)

        return min((s.find(i) for i in non_repeating), default = -1)