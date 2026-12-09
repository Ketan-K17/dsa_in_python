def print_array(arr):
    for i in arr:
        print(i, end=" ")
    print()


def insertion_sort(arr, size):
    for i in range(1, size):
        pos = i - 1
        temp = arr[i]
        while pos >= 0:
            if arr[pos] <= temp:
                break
            else:
                arr[pos + 1] = arr[pos]
            pos = pos - 1
        arr[pos + 1] = temp
        print(f"After pass {i} - ", end="")
        print_array(arr)


def main():
    arr = [17, 102, 85, 51, 34, 68]
    size = len(arr)
    print_array(arr)

    insertion_sort(arr, size)

    print_array(arr)


if __name__ == "__main__":
    main()
