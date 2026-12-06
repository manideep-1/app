// Brute force: a plain stack; the minimum is found by scanning the whole stack every time
// it is asked for. Push, Pop and Top O(1); GetMin O(n).
type MinStack struct {
	stack []int
}

func Constructor() MinStack {
	return MinStack{}
}

func (s *MinStack) Push(val int) {
	s.stack = append(s.stack, val)
}

func (s *MinStack) Pop() {
	s.stack = s.stack[:len(s.stack)-1]
}

func (s *MinStack) Top() int {
	return s.stack[len(s.stack)-1]
}

func (s *MinStack) GetMin() int {
	lowest := s.stack[0]
	for _, v := range s.stack {
		lowest = min(lowest, v)
	}
	return lowest
}
