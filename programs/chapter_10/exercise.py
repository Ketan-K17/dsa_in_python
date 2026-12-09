def print_all(arr: list):
    for ele in arr:
        if type(ele) == list:
            print_all(ele)
        else:
            print(ele, end=" ")


def main():
    arr = [
        1,
        2,
        3,
        7,
        [8, [4, 5, 6], [9, 10, 11, [12, 13, 14]]],
        [15, 16, 17, 18, 19, [20, 21, 22, [23, 24, 25, [26, 27, 29], 30, 31], 32], 33],
    ]
    print_all(arr)


if __name__ == "__main__":
    main()
