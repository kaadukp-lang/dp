import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return

    n = data[0]
    arr = data[1:1 + n]
    if not arr:
        print(0)
        return

    include = 0
    exclude = 0
    for value in arr:
        new_include = exclude + value
        new_exclude = max(include, exclude)
        include = new_include
        exclude = new_exclude

    print(max(include, exclude))


if __name__ == "__main__":
    main()
    