import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n = data[0]
	prices = data[1:1 + n]

	buy1 = -10 ** 18
	sell1 = 0
	buy2 = -10 ** 18
	sell2 = 0

	for price in prices:
		buy1 = max(buy1, -price)
		sell1 = max(sell1, buy1 + price)
		buy2 = max(buy2, sell1 - price)
		sell2 = max(sell2, buy2 + price)

	print(sell2)


if __name__ == "__main__":
	main()
