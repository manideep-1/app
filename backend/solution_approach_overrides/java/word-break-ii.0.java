class Solution {
    public List<String> wordBreakIi(String s, List<String> wordDict) {
        List<String> result = new ArrayList<>();
        build(s, wordDict, 0, new ArrayList<>(), result);
        return result;
    }

    // Try every dictionary word at the current position and keep going with the rest.
    private void build(String s, List<String> wordDict, int start, List<String> chosen, List<String> result) {
        if (start == s.length()) {
            result.add(String.join(" ", chosen));
            return;
        }
        for (String word : wordDict) {
            if (!word.isEmpty() && s.startsWith(word, start)) {
                chosen.add(word);
                build(s, wordDict, start + word.length(), chosen, result);
                chosen.remove(chosen.size() - 1);
            }
        }
    }
}
