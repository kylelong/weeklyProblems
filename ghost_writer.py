def ghostwriter(s: str) -> str:
    stack = []
    for c in s:
        if  not stack and c in '#~':
            continue
        elif c == '#':
            stack.pop()
        elif c == '~':
            stack.append(stack[-1])
        else:
            stack.append(c)
    return ''.join(stack)

assert ghostwriter("ghost")  == "ghost"
assert ghostwriter("a#~b") == "b"
assert ghostwriter("ab~c#") == "abb"
assert ghostwriter("BBB##O~") == 'BOO'