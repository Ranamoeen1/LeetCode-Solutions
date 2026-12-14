class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(mat: list[list[int]]) -> int:
            # dp[r][c] stores the maximum height of a pyramid with apex at (r, c)
            dp = [row[:] for row in mat]
            total = 0

            # Iterate bottom-up so sub-pyramids below (r, c) are already computed
            for r in range(m - 2, -1, -1):
                for c in range(1, n - 1):
                    if dp[r][c] == 1:
                        # A pyramid of height h at (r, c) requires pyramids of height h - 1
                        # at (r + 1, c - 1), (r + 1, c), and (r + 1, c + 1)
                        dp[r][c] = 1 + min(
                            dp[r + 1][c - 1],
                            dp[r + 1][c],
                            dp[r + 1][c + 1]
                        )
                        # Subtract 1 because a single cell (height 1) is not a valid pyramid
                        total += dp[r][c] - 1

            return total

        # Count upright pyramids + inverse pyramids (upright pyramids on vertically flipped grid)
        return count(grid) + count(grid[::-1])