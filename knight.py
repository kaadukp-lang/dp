import sys
from collections import deque


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 4:
		return

	start_x, start_y, target_x, target_y = data[0], data[1], data[2], data[3]
	moves = [
		(2, 1),
		(2, -1),
		(-2, 1),
		(-2, -1),
		(1, 2),
		(1, -2),
		(-1, 2),
		(-1, -2),
	]

	dist = [[-1] * 9 for _ in range(9)]
	queue = deque([(start_x, start_y)])
	dist[start_x][start_y] = 0

	while queue:
		x, y = queue.popleft()
		if x == target_x and y == target_y:
			print(dist[x][y])
			return
		for dx, dy in moves:
			nx, ny = x + dx, y + dy
			if 1 <= nx <= 8 and 1 <= ny <= 8 and dist[nx][ny] == -1:
				dist[nx][ny] = dist[x][y] + 1
				queue.append((nx, ny))

	print(-1)


if __name__ == "__main__":
	main()
