class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        rows = len(grid)
        cols = len(grid[0])

        que = collections.deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    que.append((r, c))
        
        direct = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        while que:
            r, c = que.popleft()
            for dr, dc in direct:
                nr = r + dr
                nc = c + dc
                if (nr < 0 or nr >= rows or
                    nc < 0 or nc >= cols or
                    grid[nr][nc] != (2**31 - 1)):
                    continue
                
                grid[nr][nc] = grid[r][c] + 1
                que.append((nr, nc))