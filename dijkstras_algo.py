import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	n = data[0]
	values = data[1:1 + n * n]
	graph = [values[i * n:(i + 1) * n] for i in range(n)]

	inf = 10 ** 18
	dist = [inf] * n
	used = [False] * n
	dist[0] = 0

	for _ in range(n):
		node = -1
		for i in range(n):
			if not used[i] and (node == -1 or dist[i] < dist[node]):
				node = i
		if node == -1 or dist[node] >= inf:
			break
		used[node] = True

		for nei in range(n):
			weight = graph[node][nei]
			if weight > 0 and not used[nei] and dist[node] + weight < dist[nei]:
				dist[nei] = dist[node] + weight

	for vertex in range(n):
		value = dist[vertex] if dist[vertex] < inf else -1
		print(vertex, value)


if __name__ == "__main__":
	main()
