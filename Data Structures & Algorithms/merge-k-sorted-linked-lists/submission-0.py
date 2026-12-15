# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        singleArr = []

        for i in lists:
            current = i 

            while current is not None:
                singleArr.append(current)
                current = current.next
        
        def merge_sort(arr : list[ListNode | None]):
            if len(arr) <= 1:
                return arr
            mid = len(arr) // 2 

            left = merge_sort(arr[:mid])
            right = merge_sort(arr[mid:])

            return merge(left , right)

        def merge(left , right):
            i = j = 0 
            result = [] 

            while i < len(left) and j < len(right):
                if left[i].val <= right[j].val:
                    result.append(left[i])
                    i+=1
                else:
                    result.append(right[j])
                    j+=1
            result.extend(left[i:])
            result.extend(right[j:])

            for i in range(len(result)-1):
                if (i+1) == len(result):
                    i+1 == None
                result[i].next = result[i+1]

            return result

        singleArr[:] = merge_sort(singleArr)

        return singleArr[0] if singleArr else None
            

            





        