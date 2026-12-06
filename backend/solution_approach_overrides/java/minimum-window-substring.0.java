class Solution {
    public String minimumWindowSubstring(String s, String t) {
        if (s.isEmpty() || t.isEmpty()) return "";
        Map<Character, Integer> need = new HashMap<>();
        for (char c : t.toCharArray()) need.merge(c, 1, Integer::sum);
        String best = "";
        for (int i = 0; i < s.length(); i++) {
            Map<Character, Integer> have = new HashMap<>();
            // Extend the substring that starts at i until it contains every character of t.
            for (int j = i; j < s.length(); j++) {
                have.merge(s.charAt(j), 1, Integer::sum);
                if (covers(have, need)) {
                    if (best.isEmpty() || j - i + 1 < best.length()) best = s.substring(i, j + 1);
                    break;
                }
            }
        }
        return best;
    }

    private boolean covers(Map<Character, Integer> have, Map<Character, Integer> need) {
        for (Map.Entry<Character, Integer> e : need.entrySet()) {
            if (have.getOrDefault(e.getKey(), 0) < e.getValue()) return false;
        }
        return true;
    }
}
