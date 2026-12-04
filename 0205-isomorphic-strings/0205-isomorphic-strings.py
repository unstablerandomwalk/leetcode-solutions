class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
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
        return checker(s,t) and checker(t,s)