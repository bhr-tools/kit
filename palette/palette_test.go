package palette

import "testing"

func TestNth(t *testing.T) {
	if Nth(0) != "#eb6f92" || Nth(len(Colors)) != Nth(0) || Nth(3) != "#31748f" {
		t.Fatal("palette order changed: stored colours would no longer match")
	}
}
