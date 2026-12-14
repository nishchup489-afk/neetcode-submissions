class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None
        self.prev = None

class BrowserHistory:

    def __init__(self, homepage: str):
        
        self.size = 1
        self.current = ListNode(homepage)

    def visit(self, url: str) -> None:
        newNode = ListNode(url)
        prevNode = self.current 
        self.current = newNode 

        prevNode.next = self.current
        self.current.prev = prevNode
        
        self.size +=1


    def back(self, steps: int) -> str:
        

        for _ in range(steps):
            if not self.current.prev:
                return self.current.val
            self.current = self.current.prev

        return self.current.val

    def forward(self, steps: int) -> str:
        

        if self.size ==1 :
            return self.current.val
        
        for _ in range(steps):
            if not self.current.next:
                return self.current.val
            self.current = self.current.next 

        return self.current.val
        


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)