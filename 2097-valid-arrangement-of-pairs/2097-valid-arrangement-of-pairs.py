from collections import defaultdict
class Solution:
    def validArrangement(self, pairs: list[list[int]]) -> list[list[int]]:
        adj = defaultdict(list)
        balance = defaultdict(int)  # out_degree - in_degree

        for u, v in pairs:
            adj[u].append(v)
            balance[u] += 1
            balance[v] -= 1

        # Find start node if an open Eulerian path exists
        start = pairs[0][0]
        for node, diff in balance.items():
            if diff == 1:
                start = node
                break

        stack = [start]
        circuit = []

        while stack:
            u = stack[-1]
            if adj[u]:
                v = adj[u].pop()
                stack.append(v)
            else:
                circuit.append(stack.pop())

        circuit.reverse()

        return [[circuit[i], circuit[i + 1]] for i in range(len(circuit) - 1)]