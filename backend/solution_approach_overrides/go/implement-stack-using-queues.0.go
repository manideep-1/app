// Two queues with an expensive pop: move all but the last element to the helper queue;
// the element left over is the stack top. Push O(1); Pop and Top O(n).
type MyStack struct {
	main   []int
	helper []int
}

func Constructor() MyStack {
	return MyStack{}
}

func (s *MyStack) Push(x int) {
	s.main = append(s.main, x)
}

func (s *MyStack) Pop() int {
	for len(s.main) > 1 {
		s.helper = append(s.helper, s.main[0]) // dequeue from main, enqueue to helper
		s.main = s.main[1:]
	}
	value := s.main[0]
	s.main, s.helper = s.helper, nil
	return value
}

func (s *MyStack) Top() int {
	value := s.Pop()
	s.main = append(s.main, value) // put it back
	return value
}

func (s *MyStack) Empty() bool {
	return len(s.main) == 0
}
