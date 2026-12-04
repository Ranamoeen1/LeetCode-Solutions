from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Assign unique group IDs to ungrouped items (-1)
        next_group = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        # Group-level graph
        group_adj: list[list[int]] = [[] for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        # Item-level graph
        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        # Items belonging to each group
        group_members: list[list[int]] = [[] for _ in range(total_groups)]
        for i in range(n):
            group_members[group[i]].append(i)

        # Build edges from beforeItems: u must come before v
        for v in range(n):
            gv = group[v]
            for u in beforeItems[v]:
                gu = group[u]
                if gu != gv:
                    group_adj[gu].append(gv)
                    group_indegree[gv] += 1
                else:
                    item_adj[u].append(v)
                    item_indegree[v] += 1

        def topo_sort(nodes: list[int], adj: list[list[int]], indegree: list[int]) -> list[int]:
            queue = deque(node for node in nodes if indegree[node] == 0)
            order: list[int] = []
            while queue:
                curr = queue.popleft()
                order.append(curr)
                for nxt in adj[curr]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        queue.append(nxt)
            return order if len(order) == len(nodes) else []

        # Sort groups first
        sorted_groups = topo_sort(list(range(total_groups)), group_adj, group_indegree)
        if not sorted_groups:
            return []

        # Sort items within each group
        sorted_by_group: dict[int, list[int]] = {}
        for g in sorted_groups:
            members = group_members[g]
            if not members:
                sorted_by_group[g] = []
                continue
            sorted_members = topo_sort(members, item_adj, item_indegree)
            if not sorted_members:
                return []
            sorted_by_group[g] = sorted_members

        # Combine results in topological group order
        result: list[int] = []
        for g in sorted_groups:
            result.extend(sorted_by_group[g])

        return result