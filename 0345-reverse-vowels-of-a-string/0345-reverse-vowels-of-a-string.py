class Solution:
    def reverseVowels(self, s: str) -> str:
        s = list(s)
        l,r = 0,len(s)-1
        while l<r:
            while l<r and not s[l] in "aeiouAEIOU":
                l+=1
            while l<r and not s[r] in "aeiouAEIOU":
                r-=1
            s[l], s[r] = s[r], s[l]
            l+=1
            r-=1
        return "".join(s)