import os


# printing subdirs using loops... not possible for variable depth
def print_subdirectories(directory_name):
    for filename in os.listdir(directory_name):
        if os.path.isdir(filename):
            path = os.path.join(directory_name, filename)
            print(path)

            for filename2 in os.listdir(path):
                path2 = os.path.join(path, filename2)
                if os.path.isdir(path2):
                    print(path2)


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


def main():
    countdown(10)


if __name__ == "__main__":
    main()
