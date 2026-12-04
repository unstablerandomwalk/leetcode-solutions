from collections import Counter
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        a = dict(Counter(ransomNote))
        b = dict(Counter(magazine))
        for i in a:
            if (i not in b) or (a[i] > b[i]):
                return False
        return True