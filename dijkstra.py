import sys
import heapq


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	n = data[0]
	values = data[1:1 + n * n]
	matrix = [values[i * n:(i + 1) * n] for i in range(n)]
	src = data[1 + n * n] if len(data) > 1 + n * n else 0

	inf = 10 ** 18
	dist = [inf] * n
	dist[src] = 0
	heap = [(0, src)]

	while heap:
		cost, node = heapq.heappop(heap)
		if cost != dist[node]:
			continue
		for nei in range(n):
			weight = matrix[node][nei]
			if weight <= 0:
				continue
			new_cost = cost + weight
			if new_cost < dist[nei]:
				dist[nei] = new_cost
				heapq.heappush(heap, (new_cost, nei))

	for node in range(n):
		value = dist[node] if dist[node] < inf else -1
		print(f"{src}-{node}:{value}")


if __name__ == "__main__":
	main()
