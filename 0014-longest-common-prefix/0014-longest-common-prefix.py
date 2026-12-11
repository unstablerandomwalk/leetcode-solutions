class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        length = 0
        min_length = min(len(s) for s in strs)
        y = 0
        while y == 0 and length < min_length:
            for i in range(len(strs)-1):
                if strs[i][:length+1] != strs[i+1][:length+1]:
                    y = 1
                    break
            else:
                length += 1
        return strs[0][:length]