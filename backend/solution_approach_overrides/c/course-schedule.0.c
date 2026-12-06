bool courseSchedule(int numCourses, int** prerequisites, int prerequisitesSize, int* prerequisitesColSize) {
    if (numCourses <= 0) return true;
    // Linked adjacency lists: first[c] is the first prerequisite edge of course c, next[e] the one after e.
    int *first = malloc(sizeof(int) * numCourses);
    int *next = malloc(sizeof(int) * (prerequisitesSize > 0 ? prerequisitesSize : 1));
    for (int c = 0; c < numCourses; c++) first[c] = -1;
    for (int e = 0; e < prerequisitesSize; e++) {
        next[e] = first[prerequisites[e][0]];
        first[prerequisites[e][0]] = e;
    }

    bool *seen = malloc(sizeof(bool) * numCourses);
    int *stack = malloc(sizeof(int) * numCourses);
    bool possible = true;
    // For every course, follow its prerequisites and see whether we come back to it.
    for (int start = 0; start < numCourses && possible; start++) {
        memset(seen, 0, sizeof(bool) * numCourses);
        int top = 0;
        stack[top++] = start;
        seen[start] = true;
        while (top > 0 && possible) {
            int course = stack[--top];
            for (int e = first[course]; e != -1; e = next[e]) {
                int required = prerequisites[e][1];
                if (required == start) {          // start depends on itself: a cycle
                    possible = false;
                    break;
                }
                if (!seen[required]) {
                    seen[required] = true;
                    stack[top++] = required;
                }
            }
        }
    }

    free(first);
    free(next);
    free(seen);
    free(stack);
    return possible;
}
