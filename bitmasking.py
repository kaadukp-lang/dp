import sys
from collections import deque
from functools import lru_cache


def bfs(grid, start_row, start_col):
	rows = len(grid)
	cols = len(grid[0])
	dist = [[-1] * cols for _ in range(rows)]
	queue = deque([(start_row, start_col)])
	dist[start_row][start_col] = 0

	while queue:
		row, col = queue.popleft()
		for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
			nr, nc = row + dr, col + dc
			if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] != '#' and dist[nr][nc] == -1:
				dist[nr][nc] = dist[row][col] + 1
				queue.append((nr, nc))

	return dist


def main():
	lines = [line.rstrip("\n") for line in sys.stdin.readlines() if line.strip()]
	if not lines:
		return

	first = lines[0].split()
	if len(first) >= 2 and all(part.lstrip('-').isdigit() for part in first[:2]):
		rows, cols = map(int, first[:2])
		grid_lines = [line.replace(" ", "") for line in lines[1:1 + rows]]
	else:
		grid_lines = [line.replace(" ", "") for line in lines]
		rows = len(grid_lines)
		cols = len(grid_lines[0]) if rows else 0

	if rows == 0 or cols == 0:
		print(0)
		return

	grid = [list(row) for row in grid_lines]
	points = [(0, 0)]
	for row in range(rows):
		for col in range(cols):
			if grid[row][col] == '*':
				points.append((row, col))

	point_count = len(points)
	pair_dist = [[-1] * point_count for _ in range(point_count)]

	for i, (row, col) in enumerate(points):
		distances = bfs(grid, row, col)
		for j, (nr, nc) in enumerate(points):
			pair_dist[i][j] = distances[nr][nc]
			if pair_dist[i][j] == -1:
				print(-1)
				return

	house_count = point_count - 1
	if house_count == 0:
		print(0)
		return

	full_mask = (1 << house_count) - 1
	inf = 10 ** 18

	@lru_cache(maxsize=None)
	def dp(last, mask):
		if mask == full_mask:
			return pair_dist[last][0]

		answer = inf
		for house in range(house_count):
			if (mask >> house) & 1:
				continue
			nxt = house + 1
			candidate = pair_dist[last][nxt] + dp(nxt, mask | (1 << house))
			if candidate < answer:
				answer = candidate
		return answer

	print(dp(0, 0))


if __name__ == "__main__":
	main()
