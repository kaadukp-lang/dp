import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n = data[0]
	arr = data[1:1 + n]
	left = 0
	right = n - 1

	while left < right:
		mid = (left + right) // 2
		if arr[mid] < arr[mid + 1]:
			left = mid + 1
		else:
			right = mid

	print(left)


if __name__ == "__main__":
	main()
