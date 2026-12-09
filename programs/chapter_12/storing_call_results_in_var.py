def max(arr):
    print("RECURSION", end=" ")
    if not arr:
        return None

    if len(arr) == 1:
        return arr[0]

    max_of_rem = max(
        arr[1:]
    )  # storing recursive call o/p in a variable reduces redundant calls.

    if arr[0] > max_of_rem:
        return arr[0]
    else:
        return max_of_rem


# no memoization
def fib(n):
    print("RECURSION", end=" ")
    if n == 1:
        return 0
    elif n == 2:
        return 1

    return fib(n - 1) + fib(n - 2)


def fib_v2(n, memo={}):
    print("RECURSION", end=" ")
    if n == 1:
        return 0
    elif n == 2:
        return 1

    if n not in memo:
        memo[n] = fib_v2(n - 1, memo) + fib_v2(n - 2, memo)

    return memo[n]


def main():
    # print(max([1, 2, 3, 4]))
    print(fib_v2(10))


main()
