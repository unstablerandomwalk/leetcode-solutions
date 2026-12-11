class Solution {
    public String mergeAlternately(String word1, String word2) {
        int m = word1.length(), n = word2.length();
        char[] s = new char[m + n];
        int i = 0, j = 0, k = 0;
        while (i < m && j < n) {
            s[k++] = word1.charAt(i++);
            s[k++] = word2.charAt(j++);
        }
        while (i < m) s[k++] = word1.charAt(i++);
        while (j < n) s[k++] = word2.charAt(j++);
        return new String(s);
    }
}