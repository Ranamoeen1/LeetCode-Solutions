class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0
        n = len(s)

        for word in words:
            w_len = len(word)
            if idx + w_len > n or s[idx : idx + w_len] != word:
                return False
            idx += w_len
            if idx == n:
                return True

        return False