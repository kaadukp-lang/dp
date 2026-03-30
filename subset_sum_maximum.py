import sys

sys.setrecursionlimit(1_000_000)


def main():
	lines = [line.strip() for line in sys.stdin.readlines() if line.strip()]
	if len(lines) < 3:
		return

	coins = list(map(int, lines[0].split()))
	from_nodes = list(map(int, lines[1].split()))
	to_nodes = list(map(int, lines[2].split()))
	n = len(coins)

	graph = [[] for _ in range(n)]
	for u, v in zip(from_nodes, to_nodes):
		u -= 1
		v -= 1
		if 0 <= u < n and 0 <= v < n:
			graph[u].append(v)
			graph[v].append(u)

	def dfs(node, parent):
		include = coins[node]
		exclude = 0
		for nei in graph[node]:
			if nei == parent:
				continue
			child_include, child_exclude = dfs(nei, node)
			include += child_exclude
			exclude += max(child_include, child_exclude)
		return include, exclude

	include_root, exclude_root = dfs(0, -1)
	print(max(include_root, exclude_root))


if __name__ == "__main__":
	main()
