class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        last_bucket = -2

        for i, ch in enumerate(hamsters):
            if ch == 'H':
                if last_bucket == i - 1:
                    continue
                if i + 1 < n and hamsters[i + 1] == '.':
                    last_bucket = i + 1
                    buckets += 1
                elif i > 0 and hamsters[i - 1] == '.':
                    buckets += 1
                else:
                    return -1

        return buckets


# class Solution:
#     def minimumBuckets(self, hamsters: str) -> int:
#         n = len(hamsters)
#         arr = list(hamsters)
#         buckets = 0

#         for i in range(n):
#             if arr[i] == 'H':
#                 if i > 0 and arr[i - 1] == 'B':
#                     continue
#                 if i + 1 < n and arr[i + 1] == '.':
#                     arr[i + 1] = 'B'
#                     buckets += 1
#                 elif i > 0 and arr[i - 1] == '.':
#                     arr[i - 1] = 'B'
#                     buckets += 1
#                 else:
#                     return -1

#         return buckets