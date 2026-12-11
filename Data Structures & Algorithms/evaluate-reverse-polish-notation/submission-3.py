class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        res = 0
        stack = []
        for t in tokens:
            if t in "+-*/":
                num1 = stack.pop()
                num2 = stack.pop()
                if t == '+':
                    stack.append(num1 + num2)
                elif t == '-':
                    stack.append(num2 - num1)
                elif t == '*':
                    stack.append(num1 * num2)
                else:
                    quotient = abs(num2) // abs(num1)
                    if (num2 > 0) != (num1 > 0):
                        quotient = -quotient
                    stack.append(quotient)
            else:
                stack.append(int(t))
        return stack.pop()
