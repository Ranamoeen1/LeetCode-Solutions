class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        reach = [-1] * n

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)
                if right > reach[left]:
                    reach[left] = right

        ans = 0
        best_existing = -1
        idx = 0
        i = 0

        while i < n:
            while idx <= i:
                if reach[idx] > best_existing:
                    best_existing = reach[idx]
                idx += 1

            if best_existing >= i:
                i = best_existing + 1
            else:
                ans += 1
                pos = min(n - 1, i + 1)
                i = min(n - 1, pos + 1) + 1

        return ans