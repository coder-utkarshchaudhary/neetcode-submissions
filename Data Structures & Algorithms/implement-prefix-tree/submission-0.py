class Node:
    def __init__(self, val=None):
        self.val = val
        self.neighbours = []
        self.is_word = False

class PrefixTree:
    def __init__(self):
        self.root = Node()

    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            for n in curr.neighbours:
                if n.val==char:
                    curr = n
                    break
            else:
                new = Node(char)
                curr.neighbours.append(new)
                curr = new
        curr.is_word=True

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            for n in curr.neighbours:
                if n.val==char:
                    curr = n
                    break
            else:
                return False
        return curr.is_word

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            for n in curr.neighbours:
                if n.val==char:
                    curr = n
                    break
            else:
                return False
        
        return True