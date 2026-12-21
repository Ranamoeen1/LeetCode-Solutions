from functools import lru_cache
class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)

        def get_token_options(s: str, start: int):
            end = start
            while end < len(s) and s[end].isdigit():
                end += 1

            segment = s[start:end]
            values = set()

            def backtrack(pos: int, current_sum: int):
                if pos == len(segment):
                    values.add(current_sum)
                    return
                for nxt in range(pos + 1, len(segment) + 1):
                    backtrack(nxt, current_sum + int(segment[pos:nxt]))

            backtrack(0, 0)
            return values, end

        @lru_cache(None)
        def dp(i: int, j: int, diff: int) -> bool:
            if i == n1 and j == n2:
                return diff == 0

            if diff == 0:
                if i < n1 and s1[i].isdigit():
                    vals, nxt_i = get_token_options(s1, i)
                    return any(dp(nxt_i, j, val) for val in vals)
                if j < n2 and s2[j].isdigit():
                    vals, nxt_j = get_token_options(s2, j)
                    return any(dp(i, nxt_j, -val) for val in vals)
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    return dp(i + 1, j + 1, 0)
                return False

            if diff > 0:
                if j < n2 and s2[j].isdigit():
                    vals, nxt_j = get_token_options(s2, j)
                    return any(dp(i, nxt_j, diff - val) for val in vals)
                if j < n2:
                    return dp(i, j + 1, diff - 1)
                return False

            # diff < 0
            if i < n1 and s1[i].isdigit():
                vals, nxt_i = get_token_options(s1, i)
                return any(dp(nxt_i, j, diff + val) for val in vals)
            if i < n1:
                return dp(i + 1, j, diff + 1)
            return False

        return dp(0, 0, 0)