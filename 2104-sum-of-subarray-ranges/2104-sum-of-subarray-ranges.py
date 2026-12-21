class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_extremes(is_max: bool) -> int:
            total = 0
            stack = []

            for i in range(n + 1):
                # Flush remaining elements at the end (i == n)
                while stack and (
                    i == n
                    or (nums[stack[-1]] <= nums[i] if is_max else nums[stack[-1]] >= nums[i])
                ):
                    mid = stack.pop()
                    left = mid - (stack[-1] if stack else -1)
                    right = i - mid
                    total += nums[mid] * left * right
                stack.append(i)

            return total

        return sum_subarray_extremes(True) - sum_subarray_extremes(False)