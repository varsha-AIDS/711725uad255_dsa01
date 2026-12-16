def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []

    for ch in s:
        if ch in "([{":
            stack.append(ch)

        else:
            if not stack or stack.pop() != pairs[ch]:
                return False

    return not stack


for s in ["()", "()[]{}", "(]", "([)]", "{[]}"]:
    print(is_valid(s))