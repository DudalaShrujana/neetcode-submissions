class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None

class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            curr = root
            for char in w:
                if char not in curr.children:
                    curr.children[char] = TrieNode()
                curr = curr.children[char]
            curr.word = w

        rows, cols = len(board), len(board[0])
        res = set()
        visited = set()

        def dfs(r, c, node):
            # 1. Check bounds and visited status FIRST
            if (
                r < 0
                or c < 0
                or r >= rows
                or c >= cols
                or (r, c) in visited
            ):
                return

            # 2. Define char before checking node.children
            char = board[r][c]
            if char not in node.children:
                return

            visited.add((r, c))
            node = node.children[char]

            # 3. If we found a complete word, add it to results
            if node.word:
                res.add(node.word)

            # Explore all 4 neighboring directions
            for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
                dfs(nr, nc, node)

            visited.remove((r, c))

        # Step 2: Start DFS from every cell on the board
        for r in range(rows):
            for c in range(cols):
                dfs(r, c, root)

        return list(res)
        