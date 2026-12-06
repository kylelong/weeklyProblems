def simplify_route(route: list[str])-> list[str]:
    directions = {
        "N": "S",
        "S": "N",
        "E": "W",
        "W": "E"
    }
    stack = []
    for r in route:
        if stack and directions[stack[-1]] == r:
            stack.pop()
        else:
            stack.append(r)
    return stack 

assert(simplify_route(["N", "E", "W", "S", "W"])) == ["W"]
assert(simplify_route(["N", "N", "S", "E", "W", "W"])) == ["N", "W"]
assert(simplify_route(["N", "E", "W", "S"])) == []
assert(simplify_route(["N", "E", "S", "W"])) == ["N", "E", "S", "W"]