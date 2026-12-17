def add_until_100(array):
    if not array:
        return 0

    add_rem_until_100 = add_until_100(array[1:])
    if array[0] + add_rem_until_100 > 100:
        return add_rem_until_100
    else:
        return array[0] + add_rem_until_100


def golomb(n, memo={}):
    if n == 1:
        return 1

    if (n - 1) not in memo:
        memo[n - 1] = golomb(n - 1)
    inner = memo[n - 1]

    if inner not in memo:
        memo[inner] = golomb(inner)
    mid = memo[inner]

    if (n - mid) not in memo:
        memo[n - mid] = golomb(n - mid)
    outer = memo[n - mid]

    return 1 + outer
