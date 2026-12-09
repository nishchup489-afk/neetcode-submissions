class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        digits = []

        for op in operations:
            if op.lstrip("-").isdigit():
                digits.append(int(op))
            elif op == "+":
                x = (digits[-1] + digits[-2]) if len(digits)>1 else digits[-1]
                digits.append(x)
            elif op=="C":
                digits.pop() 
            elif op == "D":
                digits.append(digits[-1]*2)

        return sum(digits)
