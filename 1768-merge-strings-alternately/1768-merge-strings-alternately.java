class Solution {
    public String mergeAlternately(String word1, String word2) {
        char[] s1 = word1.toCharArray();
        char[] s2 = word2.toCharArray();
        char[] s = new char[s1.length + s2.length];
        int i = 0, j = 0, k = 0;
        while ((i < s1.length) && (j < s2.length)){
            s[k++] = s1[i++];
            s[k++] = s2[j++];
        }
        while(i<s1.length)
        s[k++] = s1[i++];
        while(j<s2.length)
        s[k++] = s2[j++];
        return new String(s);
    }
}