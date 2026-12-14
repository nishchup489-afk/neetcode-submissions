class ListNode:
    def __init__(self, val):
        self.val = val
        self.next = None

class MyLinkedList:

    def __init__(self):
        self.head = None
        self.size = 0 

    def _getNode(self, index: int):
        if index < 0 or index >= self.size:
            return None

        current = self.head

        for _ in range(index):
            current = current.next

        return current

    def get(self, index: int) -> int:
        node = self._getNode(index)

        return node.val if node is not None else -1


    def addAtHead(self, val: int) -> None:
        self.addAtIndex(0,val)

    def addAtTail(self, val: int) -> None:
        
        self.addAtIndex(self.size,val)

    def addAtIndex(self, index: int, val: int) -> None:
        if index < 0 or index > self.size:
            return None

        current = self.head 
        newNode = ListNode(val)
        if index <= 0:
            newNode.next = current 
            self.head = newNode
        else:
            targetNode = self._getNode(index)
            prevNode = self._getNode(index-1)

            newNode.next = targetNode 
            prevNode.next = newNode
        


        self.size+=1
        

    def deleteAtIndex(self, index: int) -> None:
        if index < 0 or index >= self.size:
            return
        current = self.head

        if index == 0:
            self.head = self.head.next
        else:
            for _ in range(0, index - 1):
                current = current.next
            current.next = current.next.next

        self.size -= 1



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)