class Trie {
    private final List<String> words = new ArrayList<>();

    public Trie() {
    }

    public void insert(String word) {
        if (!words.contains(word)) words.add(word);
    }

    public boolean search(String word) {
        // Linear scan over every stored word.
        return words.contains(word);
    }

    public boolean startsWith(String prefix) {
        for (String word : words) {
            if (word.startsWith(prefix)) return true;
        }
        return false;
    }
}
