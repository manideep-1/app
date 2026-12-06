class Solution {
    public int maximumProductOfWordLengths(String[] words) {
        int best = 0;
        for (int i = 0; i < words.length; i++) {
            for (int j = i + 1; j < words.length; j++) {
                if (!shareLetter(words[i], words[j])) {
                    best = Math.max(best, words[i].length() * words[j].length());
                }
            }
        }
        return best;
    }

    // Compare the letters of both words directly.
    private boolean shareLetter(String a, String b) {
        for (char c : a.toCharArray()) {
            if (b.indexOf(c) >= 0) return true;
        }
        return false;
    }
}
