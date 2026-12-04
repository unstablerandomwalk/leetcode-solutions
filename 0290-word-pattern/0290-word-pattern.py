class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(pattern) != len(words):
            return False
        def checker(a,b):
            d = {}
            for i in range(len(a)):
                if a[i] not in d:
                    d[a[i]] = b[i]
                else:
                    if d[a[i]] == b[i]:
                        continue
                    else:
                        return False
            return True
        return checker(pattern,words) and checker(words,pattern)
