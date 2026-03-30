import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n = data[0]
	values = data[1:1 + n * n]
	graph = [values[i * n:(i + 1) * n] for i in range(n)]
	inf = 10 ** 18

	in_mst = [False] * n
	min_edge = [inf] * n
	min_edge[0] = 0
	total = 0

	for _ in range(n):
		node = -1
		for i in range(n):
			if not in_mst[i] and (node == -1 or min_edge[i] < min_edge[node]):
				node = i
		if node == -1 or min_edge[node] >= inf:
			print(-1)
			return
		in_mst[node] = True
		total += min_edge[node]

		for nei in range(n):
			weight = graph[node][nei]
			if nei != node and weight > 0 and not in_mst[nei] and weight < min_edge[nei]:
				min_edge[nei] = weight

	print(total)


if __name__ == "__main__":
	main()
