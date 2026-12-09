# vanilla stack definition


class Stack:
    def __init__(self):
        self.data = []

    def push(self, element):
        self.data.append(element)

    def pop(self):
        if len(self.data) > 0:
            return self.data.pop()
        return None

    def read(self):
        if len(self.data) > 0:
            return self.data[-1]
        return None

    def empty(self):
        return len(self.data) == 0


def check_valid_parentheses(code: str) -> bool:
    st = Stack()
    brackets = {"(": True, "[": True, "{": True, ")": True, "]": True, "}": True}
    for c in code:
        if brackets.get(c):
            if c in ["(", "{", "["]:
                st.push(c)
            else:
                if (
                    (c == ")" and st.read() != "(")
                    or (c == "}" and st.read() != "{")
                    or (c == "]" and st.read() != "[")
                ):
                    return False
                else:
                    st.pop()

    return bool(st.empty())


def reverse_string(s: str) -> str:
    st = Stack()
    for c in s:
        st.push(c)

    ans = ""
    while st.read():
        ele = st.pop()
        ans += ele

    return ans


def main():
    code1 = "(var x = 2;"
    code2 = "(var x = 2;)"
    code3 = "(var x = [1, 2, 3)];"
    string = "ketan"
    print(reverse_string(string))

    print(check_valid_parentheses(code1))
    print(check_valid_parentheses(code2))
    print(check_valid_parentheses(code3))


if __name__ == "__main__":
    main()
