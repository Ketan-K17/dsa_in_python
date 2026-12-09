def array_subset_v1(arr1: list, arr2: list) -> bool:
    # figure out which is bigger and which is smaller
    big_arr = []
    small_arr = []
    if len(arr1) >= len(arr2):
        big_arr = arr1
        small_arr = arr2
    else:
        small_arr = arr1
        big_arr = arr2

    # iterate through arrays in nested loop, smaller outside, bigger inside.
    for i in small_arr:
        found = False
        for j in big_arr:
            if i == j:
                print(f"found {i}")
                found = True
                break

        if not found:
            print(f"not found {i}")
            return False

    return True


# used dict (hash_table) here, making this O(N)
def array_subset_v2(arr1: list, arr2: list) -> bool:
    # figure out which is bigger and which is smaller
    big_arr = []
    small_arr = []
    if len(arr1) >= len(arr2):
        big_arr = arr1
        small_arr = arr2
    else:
        small_arr = arr1
        big_arr = arr2

    hash_table = {}
    for v in big_arr:
        hash_table[v] = True

    for v in small_arr:
        if not hash_table.get(v):
            return False

    return True


def main():
    arr1 = ["a", "b", "c", "d", "e", "f"]
    arr2 = ["b", "d", "f"]
    arr3 = ["b", "d", "g"]

    print(array_subset_v2(arr1, arr2))


if __name__ == "__main__":
    main()
