class Solution:
    def validArrangement(self, pairs):
        from collections import defaultdict

        graph = defaultdict(list)
        degree = defaultdict(int)

        for start, end in pairs:
            graph[start].append(end)
            degree[start] += 1
            degree[end] -= 1

        start_node = pairs[0][0]

        for node in degree:
            if degree[node] == 1:
                start_node = node
                break

        stack = [start_node]
        result = []

        while stack:
            node = stack[-1]

            if graph[node]:
                next_node = graph[node].pop()
                stack.append(next_node)
            else:
                result.append(stack.pop())

        result.reverse()

        answer = []

        for i in range(len(result) - 1):
            answer.append([result[i], result[i + 1]])

        return answer