class TrieNode:
    def __init__(self):
        self.children = {}


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, num):
        curr = self.root
        for c in str(num):
            if c not in curr.children:
                curr.children[c] = TrieNode()
            curr = curr.children[c]

    def longestPrefix(self, num):
        curr = self.root
        length = 0
        for c in str(num):
            if c not in curr.children:
                break
            curr = curr.children[c]
            length += 1
        return length


class Solution:
    def longestCommonPrefix(self, arr1: List[int], arr2: List[int]) -> int:
        trie = Trie()
        for num in arr1:
            trie.insert(num)

        res = 0
        for num in arr2:
            res = max(res, trie.longestPrefix(num))
        return res