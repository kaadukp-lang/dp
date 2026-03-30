import sys

INF = 99999


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	n = data[0]
	values = data[1:1 + n * n]
	matrix = [values[i * n:(i + 1) * n] for i in range(n)]

	dist = [[INF] * n for _ in range(n)]
	for i in range(n):
		for j in range(n):
			if i == j:
				dist[i][j] = 0
			elif matrix[i][j] != INF:
				dist[i][j] = matrix[i][j]

	for via in range(n):
		for i in range(n):
			if dist[i][via] == INF:
				continue
			for j in range(n):
				through = dist[i][via] + dist[via][j]
				if through < dist[i][j]:
					dist[i][j] = through

	for row in dist:
		print(" ".join(map(str, row)))


if __name__ == "__main__":
	main()
