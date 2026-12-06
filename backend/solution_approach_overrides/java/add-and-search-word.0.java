class WordDictionary {
    private final List<String> words = new ArrayList<>();

    public WordDictionary() {
    }

    public void addWord(String word) {
        words.add(word);
    }

    public boolean search(String word) {
        // Compare the pattern with every stored word, letter by letter.
        for (String candidate : words) {
            if (matches(word, candidate)) return true;
        }
        return false;
    }

    private boolean matches(String pattern, String candidate) {
        if (pattern.length() != candidate.length()) return false;
        for (int i = 0; i < pattern.length(); i++) {
            char p = pattern.charAt(i);
            if (p != '.' && p != candidate.charAt(i)) return false;
        }
        return true;
    }
}
