class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last_pos = {}
        total = 0

        for i, ch in enumerate(s):
            prev = last_pos.get(ch, -1)
            total += (i - prev) * (n - i)
            last_pos[ch] = i

        return total