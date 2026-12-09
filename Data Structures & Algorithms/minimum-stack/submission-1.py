class MinStack:

    def __init__(self):
        self.result = [] 
        self.stack = []
        self.history = []

    def push(self, val: int) -> None:
        if not self.history :
            self.history.append(val)
        elif self.history[-1] >= val:
            self.history.append(val)
        self.stack.append(val)
        return None

    def pop(self) -> None:
         
        if self.stack[-1] == self.history[-1]:
            self.history.pop()
        self.stack.pop()
        return None

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.history[-1]
