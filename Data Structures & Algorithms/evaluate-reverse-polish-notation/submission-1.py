class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        counter = 0
        for v in tokens:
            if v not in {"+", "-", "*", "/"}:
                stack.append(int(v))
            else: 
                a = stack.pop()
               
                b = stack.pop()
            
                if v == "+":
                    t = b + a
                elif v == "-":
                    t = b - a
                elif v == "*":
                    t = b * a
                else:
                    t = int(b / a)
                stack.append(t)
                
        return stack[0]
