import sys
from bisect import bisect_left


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n = data[0]
	arr = data[1:1 + n]
	tails = []
	for value in arr:
		pos = bisect_left(tails, value)
		if pos == len(tails):
			tails.append(value)
		else:
			tails[pos] = value

	print(len(tails))


if __name__ == "__main__":
	main()
