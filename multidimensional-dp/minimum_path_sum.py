# 64. Minimum Path Sum
# Time: O(m * n) | Space: O(m * n)
# Bottom-up DP from the bottom-right corner. res[r][c] = cheapest path
# from (r, c) to the end = grid[r][c] + min(cell below, cell to the right).
# An extra row and column of infinity act as padding so edge cells never
# pick an out-of-bounds move; res[ROWS-1][COLS] = 0 seeds the final cell.

class Solution(object):
    def minPathSum(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        ROWS, COLS = len(grid), len(grid[0])

        res = [[float("inf")] * (COLS + 1) for i in range(ROWS + 1)]
        res[ROWS - 1][COLS] = 0

        for r in range(ROWS - 1, -1, -1):
            for c in range(COLS - 1, -1, -1):
                res[r][c] = grid[r][c] + min(res[r + 1][c], res[r][c + 1])

        return res[0][0]