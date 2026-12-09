def print_array(arr, size):
    for i in arr:
        print(i, end=" ")
    print()


def bubble_sort(arr, size):
    for i in range(size - 1):
        for j in range(size - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]


def main():
    arr = [17, 102, 85, 51, 34, 68]
    size = len(arr)
    print_array(arr, size)

    bubble_sort(arr, size)

    print_array(arr, size)


if __name__ == "__main__":
    main()
