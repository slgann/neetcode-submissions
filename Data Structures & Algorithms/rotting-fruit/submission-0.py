class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        fresh = 0
        que = collections.deque()
        m = 0

        for r in range (rows):
            for c in range (cols):
                if grid[r][c] == 1:
                    fresh += 1
                if grid[r][c] == 2:
                    que.append((r, c))
        
        direct = [[1, 0], [-1,0], [0, 1], [0, -1]]

        while que and fresh > 0:
            level_size = len(que)
            for _ in range (level_size):
                r, c = que.popleft()
                for dr, dc in direct:
                    nr = r + dr
                    nc = c + dc
                    if nr < 0 or nr >= rows or nc < 0 or nc >= cols or grid[nr][nc] != 1:
                        continue
                    
                    grid[nr][nc] = 2
                    fresh -= 1
                    que.append((nr, nc))
            m += 1
        if fresh == 0:
            return m
        else:
            return -1