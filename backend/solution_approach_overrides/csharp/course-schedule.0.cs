public class Solution {
    public bool courseSchedule(int numCourses, int[][] prerequisites) {
        var graph = new Dictionary<int, List<int>>();
        foreach (int[] pre in prerequisites) {
            if (!graph.ContainsKey(pre[0])) graph[pre[0]] = new List<int>();
            graph[pre[0]].Add(pre[1]);
        }
        // A course that (indirectly) requires itself can never be taken.
        foreach (int course in graph.Keys) {
            if (DependsOnItself(graph, course)) return false;
        }
        return true;
    }

    // Follow the prerequisites of start and see whether we come back to it.
    private bool DependsOnItself(Dictionary<int, List<int>> graph, int start) {
        var seen = new HashSet<int>();
        var stack = new Stack<int>(graph[start]);
        while (stack.Count > 0) {
            int course = stack.Pop();
            if (course == start) return true;
            if (!seen.Add(course)) continue;
            if (graph.TryGetValue(course, out List<int> next)) {
                foreach (int prereq in next) stack.Push(prereq);
            }
        }
        return false;
    }
}
