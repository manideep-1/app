class Solution {
    public List<String> removeInvalidParentheses(String s) {
        List<Integer> positions = new ArrayList<>();
        for (int i = 0; i < s.length(); i++) {
            if (s.charAt(i) == '(' || s.charAt(i) == ')') positions.add(i);
        }
        // Try removing 0, 1, 2, ... parentheses in every possible way.
        for (int removals = 0; removals <= positions.size(); removals++) {
            Set<String> found = new TreeSet<>();
            collect(s, positions, 0, removals, new boolean[s.length()], found);
            if (!found.isEmpty()) return new ArrayList<>(found);
        }
        return new ArrayList<>(Arrays.asList(""));
    }

    // Choose which of the remaining parentheses to drop, then test the string that is left.
    private void collect(String s, List<Integer> positions, int from, int left, boolean[] dropped, Set<String> found) {
        if (left == 0) {
            StringBuilder candidate = new StringBuilder();
            for (int i = 0; i < s.length(); i++) {
                if (!dropped[i]) candidate.append(s.charAt(i));
            }
            if (isValid(candidate)) found.add(candidate.toString());
            return;
        }
        for (int p = from; p <= positions.size() - left; p++) {
            dropped[positions.get(p)] = true;
            collect(s, positions, p + 1, left - 1, dropped, found);
            dropped[positions.get(p)] = false;
        }
    }

    private boolean isValid(CharSequence text) {
        int balance = 0;
        for (int i = 0; i < text.length(); i++) {
            if (text.charAt(i) == '(') balance++;
            else if (text.charAt(i) == ')' && --balance < 0) return false;
        }
        return balance == 0;
    }
}
