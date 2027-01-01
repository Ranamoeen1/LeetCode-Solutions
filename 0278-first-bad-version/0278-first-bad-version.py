# The isBadVersion API is already defined for you.
# def isBadVersion(version: int) -> bool:

class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n
        
        while left < right:
            mid = left + (right - left) // 2
            if isBadVersion(mid):
                # mid might be the first bad version, so keep it in the search space
                right = mid
            else:
                # mid is good, so the first bad version must be after mid
                left = mid + 1
                
        return left