import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, k = data[0], data[1]
	arr = data[2:2 + n]
	freq = [0] * k
	for value in arr:
		freq[value % k] += 1

	answer = min(freq[0], 1)
	for rem in range(1, (k + 1) // 2):
		answer += max(freq[rem], freq[k - rem])
	if k % 2 == 0:
		answer += min(freq[k // 2], 1)

	print(answer)


if __name__ == "__main__":
	main()
