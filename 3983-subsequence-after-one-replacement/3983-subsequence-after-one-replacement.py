class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)

        # suffix_start[i] = earliest index j in t such that s[i:] is a subsequence of t[j:]
        suffix_start = [-1] * (m + 1)
        suffix_start[m] = n

        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suffix_start[i] = j
            j -= 1

        # Greedy left-to-right pass allowing a single replacement at index i
        t_ptr = 0
        for i in range(m):
            # Can we replace s[i] using some character in t[t_ptr : suffix_start[i + 1]]?
            if suffix_start[i + 1] != -1 and t_ptr < suffix_start[i + 1]:
                return True

            # Otherwise, advance t_ptr to keep matching s[i] normally
            while t_ptr < n and t[t_ptr] != s[i]:
                t_ptr += 1
            if t_ptr == n:
                return False
            t_ptr += 1

        # Matched entire s without needing a replacement (or replaced at the end)
        return True