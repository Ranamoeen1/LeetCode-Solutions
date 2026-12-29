class Solution:
  def maxProfit(
      self, n: int, edges: List[List[int]], score: List[int]
  ) -> int:
    # Fast path: if there are no dependencies, assign smallest scores first
    if not edges:
      score.sort()
      return sum(s * (i + 1) for i, s in enumerate(score))

    # prereq[v] holds the bitmask of all nodes u that must come before v
    prereq = [0] * n
    for u, v in edges:
      prereq[v] |= 1 << u

    full_mask = (1 << n) - 1
    dp = [-1] * (1 << n)
    dp[0] = 0

    for mask in range(full_mask):
      curr_profit = dp[mask]
      if curr_profit == -1:
        continue

      pos = mask.bit_count() + 1

      # Iterate only over nodes not yet in mask
      rem = full_mask ^ mask
      while rem:
        lsb = rem & -rem
        v = lsb.bit_length() - 1
        rem ^= lsb

        # Check if all prerequisites of v are already processed
        if (mask & prereq[v]) == prereq[v]:
          nxt = mask | lsb
          val = curr_profit + pos * score[v]
          if val > dp[nxt]:
            dp[nxt] = val

    return dp[full_mask]