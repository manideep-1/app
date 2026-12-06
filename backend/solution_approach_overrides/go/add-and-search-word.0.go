// Brute force: keep every word in a plain list and compare the pattern with each of them.
// AddWord O(1); Search O(N * L) for N stored words of length L.
type WordDictionary struct {
	words []string
}

func Constructor() WordDictionary {
	return WordDictionary{}
}

func (d *WordDictionary) AddWord(word string) {
	d.words = append(d.words, word)
}

func (d *WordDictionary) Search(word string) bool {
	for _, candidate := range d.words {
		if len(candidate) != len(word) {
			continue
		}
		// Compare letter by letter; '.' matches anything.
		match := true
		for i := 0; i < len(word); i++ {
			if word[i] != '.' && word[i] != candidate[i] {
				match = false
				break
			}
		}
		if match {
			return true
		}
	}
	return false
}
