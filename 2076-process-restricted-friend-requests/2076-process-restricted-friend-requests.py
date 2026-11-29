class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        
        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]  # Path compression
                i = parent[i]
            return i

        result = []
        for u, v in requests:
            root_u, root_v = find(u), find(v)
            
            # If they are already in the same friend group, the request succeeds
            if root_u == root_v:
                result.append(True)
                continue
            
            # Check if merging root_u and root_v violates any restriction
            can_connect = True
            for x, y in restrictions:
                root_x, root_y = find(x), find(y)
                if (root_x == root_u and root_y == root_v) or (root_x == root_v and root_y == root_u):
                    can_connect = False
                    break
            
            if can_connect:
                parent[root_u] = root_v  # Union the two groups
                result.append(True)
            else:
                result.append(False)
                
        return result