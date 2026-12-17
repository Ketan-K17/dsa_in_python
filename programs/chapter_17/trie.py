class TrieNode:
    def __init__(self):
        self.children = {}


class Trie:
    def __init__(self):
        self.root = TrieNode()

    # see if a word/prefix exists in the trie. we don't care
    # (yet), whether the given word is complete or just a
    # prefix of a bigger word, so long as the string exists
    # in the trie, this helps with autocomplete feature
    def search(self, string):
        current = self.root

        for c in string:
            if not current.children.get(c):
                return None

            current = current.children[c]

        return current

    def insert(self, string):
        current = self.root

        # traverse the trie, finding chars from string as long as you can
        # and then beginning to insert children
        for c in string:
            if not current.children.get(c):
                current.children[c] = TrieNode()

            current = current.children[c]

        current.children["*"] = None


def main():
    trie = Trie()
    trie.insert("ketan")
    trie.insert("nidhi")

    if trie.search("nidhi"):
        print("found!")
    else:
        print("not found!")


main()
