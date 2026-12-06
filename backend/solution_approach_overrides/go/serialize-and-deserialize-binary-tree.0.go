import (
	"strconv"
	"strings"
)

// Level-order traversal with "#" for missing children: "1,2,3,#,#,4,5,#,#,#,#".
// Decoding reads the values back level by level. Both directions are O(n).
type Codec struct{}

func Constructor() Codec {
	return Codec{}
}

// Encodes a tree to a single string.
func (c *Codec) serialize(root *TreeNode) string {
	tokens := []string{}
	queue := []*TreeNode{root}
	for len(queue) > 0 {
		node := queue[0]
		queue = queue[1:]
		if node == nil {
			tokens = append(tokens, "#")
			continue
		}
		tokens = append(tokens, strconv.Itoa(node.Val))
		queue = append(queue, node.Left, node.Right)
	}
	return strings.Join(tokens, ",")
}

// Decodes your encoded data to a tree.
func (c *Codec) deserialize(data string) *TreeNode {
	tokens := strings.Split(data, ",")
	if len(tokens) == 0 || tokens[0] == "#" || tokens[0] == "" {
		return nil
	}
	newNode := func(token string) *TreeNode {
		if token == "#" {
			return nil
		}
		val, _ := strconv.Atoi(token)
		return &TreeNode{Val: val}
	}

	root := newNode(tokens[0])
	queue := []*TreeNode{root}
	// Every node taken from the queue owns the next two tokens: its left and right child.
	for next := 1; len(queue) > 0 && next+1 < len(tokens); next += 2 {
		node := queue[0]
		queue = queue[1:]
		node.Left = newNode(tokens[next])
		node.Right = newNode(tokens[next+1])
		if node.Left != nil {
			queue = append(queue, node.Left)
		}
		if node.Right != nil {
			queue = append(queue, node.Right)
		}
	}
	return root
}
