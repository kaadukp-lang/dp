import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 4:
		return

	n = data[0]
	arr = data[1:1 + n]
	target = data[1 + n]
	size = data[2 + n]

	if size <= 0 or n % size != 0:
		print(0)
		return

	for start in range(0, n, size):
		found = False
		for index in range(start, start + size):
			if arr[index] == target:
				found = True
				break
		if not found:
			print(0)
			return

	print(1)


if __name__ == "__main__":
	main()
