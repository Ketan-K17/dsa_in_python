import math


# Q4. convert from N^2 to N
def greatest_number(array):
    if not array:
        return None
    for i in array:
        # Assume for now that i is the greatest:
        is_i_the_greatest = True
        for j in array:
            # If we find another value that is greater than i,
            # i is not the greatest:
            if j > i:
                is_i_the_greatest = False
        # If, by the time we checked all the other numbers, i
        # is still the greatest, it means that i is the greatest number:
        if is_i_the_greatest:
            return i


def greatest_number_v2(array):
    if not array:
        return None

    max_id = -1
    max_val = -math.inf
    for id, val in enumerate(array):
        if val > max_val:
            max_id = id
            max_val = val

    return max_id


def main():
    arr = [51, 34, 102, 85, 17, 68]
    print(greatest_number_v2(arr))


if __name__ == "__main__":
    main()
