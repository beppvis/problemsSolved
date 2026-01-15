import sys
import heapq

input = sys.stdin.readline

line = input().split()
n, m, k = map(int, line)

graph = [[] for _ in range(n + 1)]

num_edges = (n - 1) + m
for _ in range(num_edges):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))

all_pairs_dists = []


visited = [[float('inf') for _ in range(n+1)] for _ in range(n+1)]

for i in range(1, k + 1):
    distances = [float('inf')] * (n + 1)
    pq = [(0, i)]
    distances[i] = 0
    while pq:
        current_dist, u = heapq.heappop(pq)
        for v, weight in graph[u]:
            if visited[v][u] < float('inf'):
                distances[v] = visited[v][u]
                continue

            new_dist = current_dist + weight
            if new_dist < distances[v]:
                distances[v] = new_dist
                heapq.heappush(pq, (new_dist, v))

    row_for_i = []
    for j in range(1, k + 1):
        visited[i][j] = distances[j]
        visited[j][i] = distances[j]
        row_for_i.append(distances[j])
    all_pairs_dists.append(row_for_i)
for row in all_pairs_dists:
    print(*row)
