def print_array(arr, size):
    for i in arr:
        print(i, end=" ")
    print()


def selection_sort(arr, size):
    for i in range(size - 1):
        min_id = i
        for j in range(i, size):
            if arr[j] < arr[min_id]:
                min_id = j
        arr[i], arr[min_id] = arr[min_id], arr[i]
        print(f"After pass {i + 1}: ", end="")
        print_array(arr, size)


def main():
    arr = [17, 102, 85, 51, 34, 68]
    size = len(arr)
    print_array(arr, size)

    selection_sort(arr, size)

    print_array(arr, size)


if __name__ == "__main__":
    main()
