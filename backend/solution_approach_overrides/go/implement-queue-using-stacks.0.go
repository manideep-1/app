// Two stacks with an expensive push: move everything aside, put x at the bottom and move
// everything back, so the oldest element always stays on top. Push O(n); the rest O(1).
type MyQueue struct {
	stack  []int
	helper []int
}

func Constructor() MyQueue {
	return MyQueue{}
}

func (q *MyQueue) Push(x int) {
	for len(q.stack) > 0 {
		q.helper = append(q.helper, q.stack[len(q.stack)-1])
		q.stack = q.stack[:len(q.stack)-1]
	}
	q.stack = append(q.stack, x)
	for len(q.helper) > 0 {
		q.stack = append(q.stack, q.helper[len(q.helper)-1])
		q.helper = q.helper[:len(q.helper)-1]
	}
}

func (q *MyQueue) Pop() int {
	front := q.stack[len(q.stack)-1]
	q.stack = q.stack[:len(q.stack)-1]
	return front
}

func (q *MyQueue) Peek() int {
	return q.stack[len(q.stack)-1]
}

func (q *MyQueue) Empty() bool {
	return len(q.stack) == 0
}
