
# Definition for singly-linked list
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode(0)
        current = dummy
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0

            total = val1 + val2 + carry

            carry = total // 10
            digit = total % 10

            current.next = ListNode(digit)
            current = current.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.next


# Convert Python list into linked list
def createLinkedList(nums):
    dummy = ListNode(0)
    current = dummy

    for num in nums:
        current.next = ListNode(num)
        current = current.next

    return dummy.next


# Print linked list
def printLinkedList(head):
    result = []

    while head:
        result.append(head.val)
        head = head.next

    print(result)


# Main program
l1 = createLinkedList([2, 4, 3])
l2 = createLinkedList([5, 6, 4])

obj = Solution()
answer = obj.addTwoNumbers(l1, l2)

print("Input 1: [2, 4, 3]")
print("Input 2: [5, 6, 4]")
print("Output:")
printLinkedList(answer)
