import "strings"

// Brute force: no tree at all, just a list of the inserted words that is scanned linearly.
// Insert, Search and StartsWith are all O(N * L) for N stored words of length L.
type Trie struct {
	words []string
}

func Constructor() Trie {
	return Trie{}
}

func (t *Trie) Insert(word string) {
	if !t.Search(word) {
		t.words = append(t.words, word)
	}
}

func (t *Trie) Search(word string) bool {
	for _, w := range t.words {
		if w == word {
			return true
		}
	}
	return false
}

func (t *Trie) StartsWith(prefix string) bool {
	for _, w := range t.words {
		if strings.HasPrefix(w, prefix) {
			return true
		}
	}
	return false
}
