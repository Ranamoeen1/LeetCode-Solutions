from collections import defaultdict


class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        if m > n:
            return False

        can_map: dict[str, set[str]] = defaultdict(set)
        for old, new in mappings:
            can_map[old].add(new)

        for start in range(n - m + 1):
            matched = True
            for offset in range(m):
                src_char = sub[offset]
                target_char = s[start + offset]
                if src_char != target_char and target_char not in can_map[src_char]:
                    matched = False
                    break
            if matched:
                return True

        return False