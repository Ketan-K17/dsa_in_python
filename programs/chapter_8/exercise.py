def find_duplicate_strings(arr: list[str]) -> str | None:
    hash_table = {}

    for v in arr:
        if hash_table.get(v):
            return v
        hash_table[v] = True

    return None


def find_missing_letter(string: str) -> str:
    hash_table = {}
    for s in string:
        hash_table[s] = True

    for s in "abcdefghijklmnopqrstuvwxyz":
        if not hash_table.get(s):
            return s


def main():
    arr1 = ["a", "b", "c", "d", "c", "f"]
    arr2 = ["b", "d", "f"]
    arr3 = ["b", "d", "g"]
    str1 = "the quick brown box jumps over a lazy dog"
    print(find_missing_letter(str1))


if __name__ == "__main__":
    main()
