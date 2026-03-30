import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 3:
		return

	n = data[0]
	arr = data[1:1 + n]
	target = data[1 + n]

	possible = [False] * (target + 1)
	possible[0] = True
	for value in arr:
		upper = target
		while upper >= value:
			if possible[upper - value]:
				possible[upper] = True
			upper -= 1

	print("Yes" if possible[target] else "No")


if __name__ == "__main__":
	main()
