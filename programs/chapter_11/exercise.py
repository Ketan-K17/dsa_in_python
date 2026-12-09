def count_chars(arr: list) -> int:
    if not arr:
        return 0
    return len(arr[0]) + count_chars(arr[1:])


# v1
def collect_even(arr: list, collection=[]) -> list:
    if not arr:
        return collection

    if arr[0] % 2 == 0:
        collection.append(arr[0])

    return collect_even(arr[1:], collection)


def collect_even_v2(arr: list) -> list:
    if not arr:
        return []

    if arr[0] % 2 == 0:
        return [arr[0]] + collect_even_v2(arr[1:])
    else:
        return collect_even_v2(arr[1:])


def select_triangular_number(n):
    if n <= 0:
        return 0
    return n + select_triangular_number(n - 1)


def find_first_x(string):
    if string[0] == "x":
        return 0

    return find_first_x(string[1:]) + 1


def count_shortest_paths(rows, cols):
    if rows == 1 or cols == 1:
        return 1

    return count_shortest_paths(rows - 1, cols) + count_shortest_paths(rows, cols - 1)


def main():
    arr = ["ab", "c", "def", "ghij"]
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # print(count_chars(arr))
    # ans = collect_even_v2(nums)
    # print(ans)

    # n = 7
    # print(select_triangular_number(n))

    # print(find_first_x("abcdefghijklmnopqrstuvwxyz"))

    print(count_shortest_paths(7, 3))


main()
