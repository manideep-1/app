class Solution {
    public boolean isValid(String s) {
        // Keep deleting adjacent matching pairs; a valid string shrinks to nothing.
        String previous;
        do {
            previous = s;
            s = s.replace("()", "").replace("[]", "").replace("{}", "");
        } while (!s.equals(previous));
        return s.isEmpty();
    }
}
