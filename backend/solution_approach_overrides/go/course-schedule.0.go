// Brute force: for every course, follow its prerequisites and see whether we come back
// to the same course. Time O(V * (V + E)), space O(V + E).
func courseSchedule(numCourses int, prerequisites [][]int) bool {
	prereqs := map[int][]int{}
	for _, p := range prerequisites {
		prereqs[p[0]] = append(prereqs[p[0]], p[1])
	}

	// dependsOnItself walks everything reachable from start, looking for start again.
	dependsOnItself := func(start int) bool {
		seen := map[int]bool{}
		stack := append([]int{}, prereqs[start]...)
		for len(stack) > 0 {
			course := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			if course == start {
				return true
			}
			if !seen[course] {
				seen[course] = true
				stack = append(stack, prereqs[course]...)
			}
		}
		return false
	}

	for course := range prereqs {
		if dependsOnItself(course) {
			return false
		}
	}
	return true
}
