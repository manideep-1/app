class Solution {
    public boolean courseSchedule(int numCourses, int[][] prerequisites) {
        Map<Integer, List<Integer>> graph = new HashMap<>();
        for (int[] pre : prerequisites) {
            graph.computeIfAbsent(pre[0], key -> new ArrayList<>()).add(pre[1]);
        }
        // For every course, follow its prerequisites and see whether we come back to it.
        for (int course : graph.keySet()) {
            if (dependsOnItself(graph, course)) return false;
        }
        return true;
    }

    private boolean dependsOnItself(Map<Integer, List<Integer>> graph, int start) {
        Set<Integer> seen = new HashSet<>();
        Deque<Integer> stack = new ArrayDeque<>(graph.get(start));
        while (!stack.isEmpty()) {
            int course = stack.pop();
            if (course == start) return true;
            if (seen.add(course)) {
                for (int next : graph.getOrDefault(course, new ArrayList<>())) stack.push(next);
            }
        }
        return false;
    }
}
