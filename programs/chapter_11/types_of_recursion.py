import os

# type 1: recursion to do 1 thing repeatedly, for maybe an unknown number of times.
# Such functions usually have the recursive call at the very end.


def recursive_print_subdirectories(directory_name):
    for filename in os.listdir(directory_name):
        path = os.path.join(directory_name, filename)
        if os.path.isdir(path):
            print(path)
            recursive_print_subdirectories(path)


def countdown(num):
    print(num, end=" ")
    if num > 1:
        countdown(num - 1)


# type 1*: recursive call still at the end, but you pass args which change.
def double_array(arr, i=0):
    if i >= len(arr):
        return
    arr[i] *= 2
    double_array(arr, i + 1)


# type 2: recursion to solve problems top-down style. i.e. ans(problem) = some computation + ans(subproblem). The recursive call usually has something attached to it.


def array_sum(arr):
    if len(arr) == 1:
        return arr[0]
    return arr[0] + array_sum(arr[1:])


# TIP: assume subproblem is solved, and try to understand what computation is needed to get from subproblem to the next bigger problem. e.g. here between subp and bigger p, we realise that we need to place the first letter of the string at the back of the result
def reverse_string(string):
    if len(string) == 1:
        return string[0]
    return reverse_string(string[1:]) + string[0]


def count_x(string):
    if not string:
        return 0

    if string[0] == "x":
        return 1 + count_x(string[1:])
    else:
        return count_x(string[1:])


def main():
    arr = [1, 2, 3, 4, 5]
    # double_array(arr)
    # for i in arr:
    #     print(i, end=" ")
    #
    # print(array_sum(arr))

    string = "nidhi"

    # print(reverse_string(string))
    print(count_x(string))


if __name__ == "__main__":
    main()
