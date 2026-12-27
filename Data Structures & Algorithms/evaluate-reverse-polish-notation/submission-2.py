
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        ops = {
            "+": lambda a,b: a + b,
            "-": lambda a,b: a - b,
            "*": lambda a,b: a*b,
            "/": lambda a, b: a/b,
        }
        stack = []
        result = 0
        for c in tokens:
            if c in "+-*/":
                if len(stack) > 1:
                    x1 = int(stack.pop())
                    x2 = int(stack.pop())
                    result = ops[c](x2,x1)
                    stack.append(result)
            else:
                stack.append(c)
        print(stack[0])
        return int(stack[0])

        