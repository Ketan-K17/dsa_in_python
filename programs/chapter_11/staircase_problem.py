def count_ways(n: int):
    if n == 1:
        return 1
    elif n == 2:
        return 2
    elif n == 3:
        return 4

    return count_ways(n - 1) + count_ways(n - 2) + count_ways(n - 3)


def main():
    print(count_ways(10))


if __name__ == "__main__":
    main()
