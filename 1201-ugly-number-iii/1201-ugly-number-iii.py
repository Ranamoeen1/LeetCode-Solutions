import math


class Solution:

  def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
    # Helper function to compute Least Common Multiple
    def lcm(x: int, y: int) -> int:
      return (x * y) // math.gcd(x, y)

    # Precompute pairwise and triple LCMs
    ab = lcm(a, b)
    bc = lcm(b, c)
    ac = lcm(a, c)
    abc = lcm(ab, c)

    # Count how many ugly numbers are <= x
    def count_ugly(x: int) -> int:
      return (
          (x // a)
          + (x // b)
          + (x // c)
          - (x // ab)
          - (x // bc)
          - (x // ac)
          + (x // abc)
      )

    # Binary search on the answer space [1, 2 * 10^9]
    left, right = 1, 2 * (10**9)

    while left < right:
      mid = left + (right - left) // 2
      if count_ugly(mid) < n:
        left = mid + 1
      else:
        right = mid

    return left