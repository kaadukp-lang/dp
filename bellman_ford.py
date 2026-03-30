import sys


def build_path(parent, src, dest):
	if dest == src:
		return [src]
	path = []
	current = dest
	seen = set()
	while current != -1 and current not in seen:
		seen.add(current)
		path.append(current)
		if current == src:
			break
		current = parent[current]
	if not path or path[-1] != src:
		return []
	path.reverse()
	return path


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, e = data[0], data[1]
	index = 2
	edges = []
	for _ in range(e):
		if index + 2 >= len(data):
			break
		u, v, w = data[index], data[index + 1], data[index + 2]
		edges.append((u, v, w))
		index += 3
	src = data[index] if index < len(data) else 0

	inf = 10 ** 18
	dist = [inf] * n
	parent = [-1] * n
	dist[src] = 0

	for _ in range(n - 1):
		changed = False
		for u, v, w in edges:
			if 0 <= u < n and 0 <= v < n and dist[u] < inf and dist[u] + w < dist[v]:
				dist[v] = dist[u] + w
				parent[v] = u
				changed = True
		if not changed:
			break

	for u, v, w in edges:
		if 0 <= u < n and 0 <= v < n and dist[u] < inf and dist[u] + w < dist[v]:
			print("Negative cycle detected")
			return

	for node in range(n):
		if dist[node] >= inf:
			print(f"{src}-{node}:-1")
			continue
		path = build_path(parent, src, node)
		if path:
			print(f"{src}-{node}:{dist[node]} {' '.join(map(str, path))}")
		else:
			print(f"{src}-{node}:{dist[node]}")


if __name__ == "__main__":
	main()
