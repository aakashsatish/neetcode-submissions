class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])
        seen = set()
        area = 0

        def dfs(r, c):
            if r == ROWS or r < 0 or c == COLS or c < 0 or (r,c) in seen or grid[r][c] == 0:
                return 0
            seen.add((r,c))

            return 1 + dfs(r + 1, c) + dfs(r, c + 1) + dfs(r - 1, c) + dfs(r, c - 1)

        for r in range(ROWS):
            for c in range(COLS):
                area = max(area, dfs(r,c))
        return area


