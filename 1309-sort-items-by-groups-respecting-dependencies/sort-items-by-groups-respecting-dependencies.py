class Solution:
    def sortItems(self, n, m, group, beforeItems):
        # Give every ungrouped item its own group
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Item graph and group graph
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_graph = [[] for _ in range(m)]
        group_indegree = [0] * m

        # Build graphs
        for i in range(n):
            for prev in beforeItems[i]:
                item_graph[prev].append(i)
                item_indegree[i] += 1

                if group[prev] != group[i]:
                    group_graph[group[prev]].append(group[i])
                    group_indegree[group[i]] += 1

        # Topological sort function
        def topo(graph, indegree):
            queue = []

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    queue.append(i)

            result = []
            index = 0

            while index < len(queue):
                node = queue[index]
                index += 1
                result.append(node)

                for nxt in graph[node]:
                    indegree[nxt] -= 1

                    if indegree[nxt] == 0:
                        queue.append(nxt)

            if len(result) != len(graph):
                return []

            return result

        # Sort groups
        sorted_groups = topo(group_graph, group_indegree)

        if not sorted_groups:
            return []

        # Sort all items
        sorted_items = topo(item_graph, item_indegree)

        if not sorted_items:
            return []

        # Put items into their groups
        items_in_group = [[] for _ in range(m)]

        for item in sorted_items:
            items_in_group[group[item]].append(item)

        # Build final answer according to group order
        answer = []

        for g in sorted_groups:
            answer.extend(items_in_group[g])

        return answer