"""
LeetCode 2. Add Two Numbers / 两数相加
=====================================

题意
----
给定两个非空链表 l1、l2，分别表示两个非负整数。
数字按“逆序”存储：链表头结点是个位。
每个结点只存一位数字 (0~9)。
返回一个新链表，表示两数之和（同样逆序）。

例如：
l1: 2 -> 4 -> 3   表示 342
l2: 5 -> 6 -> 4   表示 465
结果：7 -> 0 -> 8 表示 807

核心思路（竖式加法）
--------------------
从个位开始逐位相加，维护进位 carry：
sum = x + y + carry
当前位 = sum % 10
进位   = sum // 10

用 dummy（哑节点）作为结果链表的假头，避免处理“第一个节点”的特判。

复杂度
------
时间：O(n)  (n 为较长链表长度)
空间：O(n)  (结果链表)
"""

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solve:
    def addTwoNumbers(self, L1, L2):
        dummy = ListNode(0)
        cur = dummy
        carry = 0

        while L1 or L2 or carry:
            x = L1.val if L1 else 0
            y = L2.val if L2 else 0

            s = x + y + carry
            carry = s //10
            cur.next = ListNode(s % 10)
            cur = cur.next

            L1 = L1.next if L1 else None
            L2 = L2.next if L2 else None

        return dummy.next
    

# ===== 示例 =====

# # 构造链表：2 -> 4 -> 3
# l1 = ListNode(2, ListNode(4, ListNode(3)))
# # 构造链表：5 -> 6 -> 4
# l2 = ListNode(5, ListNode(6, ListNode(4)))

# 链表 l1：2 -> 4 -> 3
n1 = ListNode(2)
n2 = ListNode(4)
n3 = ListNode(3)
n1.next = n2
n2.next = n3
l1 = n1

# 链表 l2：5 -> 6 -> 4
m1 = ListNode(5)
m2 = ListNode(6)
m3 = ListNode(4)
m1.next = m2
m2.next = m3
l2 = m1








res = Solve().addTwoNumbers(l1, l2)

# 打印结果链表
while res:
    print(res.val, end=" ")
    res = res.next
# 输出：7 0 8
