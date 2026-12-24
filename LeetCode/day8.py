

# Notes:
# - work on slicing 
# - hashset "&" apprach
# - .pop() works on arrays too, is o(1) complex 
# - Deque object 
# - Question 8
# - Question 9 / heaps 





##SECTION - Question 1: Running Sum -> o(n)
def running_sum(nums):
    
    answer = [] 
    array = []
    
    for num in nums:
        array.append(num)
        answer.append(sum(array))
        
        
    return answer 
# print(running_sum([1, 2, 3, 4]))
# print(running_sum([5]))
        



##SECTION - Question 2: Rotate a List -> o(n) / # k may be larger than the length of the list. Practice list slicing.
def rotate(nums, k):
    
    # checks if nums is 0 or not . dont want to divide by 0
    if not nums:
        return []
    # full loops change nothing, so keep only the remainder
    # k is now how many items move to the front
    # wrap method 
    k = k % len(nums) 
    
    
    
   
    elements = nums[:-k-1:-1]  # [5,4] -> stops right before -k-1, so -k is included
    reverse_elements = elements[::-1] # [4,5]
    answer = [] 

    for x in reverse_elements:
        answer.append(x)

    for i in range(len(nums) - k):
        answer.append(nums[i])
        
    return answer 
# print(rotate([1, 2, 3, 4, 5], 2))
# print(rotate([1, 2], 3))




##SECTION - Question 3: Character Counts
def char_count(s):
    hashmap = {}
    
    for char in s:
        if s in hashmap:
            hashmap[char] += 1
        else:
            hashmap[char] =1 
            
#     return hashmap 
# print(char_count("banana"))
# print(char_count(""))




##SECTION - Question 4: Common Elements Sorted 
def common_elements(a:list, b:list):
    
        
    hashsetA = set(a) # this removes duplicated 
    hashsetB = set(b) # this removes
    answer_hashset = hashsetA & hashsetB # YOU CAN ONLY DO THIS WITH SETS, this checks what values they have in common 

    return sorted(answer_hashset)
# print(common_elements([1, 2, 2, 3], [2, 3, 4]))





##SECTION - Question 5: Build a Stack
class Stack:
    
    def __init__(self):
        self.stack = [] # an array  
    
    
    def push(self, value):
        self.stack.append(value) 
    
    
    def pop(self):
        if self.size() == 0:
            return None 
        else:
            return self.stack.pop()
        
    
    def peek(self):
        
        if self.size() == 0:
            return None 
        else:
            return self.stack[-1] 
    
    
    def is_empty(self):
        return len(self.stack) == 0  
    
    
    def size(self):
        return len(self.stack)    
# s = Stack()
# s.push(1)
# s.push(2)
# print(s.peek())
# print(s.pop())
# print(s.size())
# print(s.is_empty())




##SECTION - Question 6: Balanced Parentheses
def is_balanced(s):
    stack = [] 
    
    for char in s:
        
        if char == "(":
            stack.append(char) 
        
        else:
            
            if char[-1] == ")":
                stack.pop()
            
            else:
                return False 
            
    
    return len(stack) == 0  
# print(is_balanced("(())"))
# print(is_balanced("(()"))




##SECTION - Question 7: Build a Queue / first in first out 
from collections import deque #! is a list that is suppose to help with queues 
class Queue:
    
    def __init__(self):
        self.q = deque() # make ur object   

    
    # add to the back of the line, nothing has to move: O(1)
    def enqueue(self, value):
        self.q.append(value)
    
    
    def dequeue(self):
        
        if not self.q:
            return None 
        
        # O(1) because a deque removes from the front without shifting items
        else:  
            return self.q.popleft()
    
    
    def peek(self):
        # if ur queue is empty 
        if not self.q:
            return None 
    
        else:
            return self.q[0]
    
    
    def is_empty(self):
        return len(self.q) == 0  
    
    
    def size(self):
        return len(self.q) 
    
    


#! REVIEW
##SECTION - Question 8: Recent Requests -> 
from collections import deque
def count_recent(times, window):
    
    
    answer = []
    
    q = deque()
    
    
    for t in times:
        
        q.append(t)
        
        while q[0] < t - window:
            q.popleft()
            
            
        answer.append(len(q)) 
    
    
    return answer 
# print(count_recent([1, 100, 3001, 3002], 3000))  # [1, 2, 3, 3]
# print(count_recent([5], 10))                     # [1]
# print(count_recent([1, 2, 3, 100], 10))          # [1, 2, 3, 1]



# ---------------------------------------------

#! REVIEW

# A heap is -> A heap is a container that always keeps the smallest item ready at the front. so you can grab it quickly.

# A heap is a container that always keeps the smallest item ready at the front, so you can grab it quickly.

# Think of a hospital waiting room: it doesn't matter who arrived first, the most urgent person always goes next. A heap works like that, except "most urgent" means smallest number.

# How it looks: a tree where every parent is smaller than or equal to its children. So the smallest is always at the top.


#         1
#       /   \
#      3     2
#     / \
#    5   4



# Question 9: Sort With a Heap -> may not use sorted() or .sort()
import heapq 
def heap_sort(nums):


    heap = nums[:]          # copy, new list with the same items.
    heapq.heapify(heap)     # turn the list into a heap, O(n) 
    
    answer = []
    
    while heap:
        answer.append(heapq.heappop(heap)) # heappop removes the smallest first -> 
                                           # it removes the smallest item from the 
                                           # heap and gives it back to you.
    return answer 
    
# print(heap_sort([5, 3, 8, 1]))
# print(heap_sort([]))



##SECTION - Question 10: Kth Largest (a heap question) gets the lowest values first, so opposite of that
import heapq 


def kth_largest(nums, k):
    heap = []

    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)   # too many, drop the smallest

    return heap[0]

print(kth_largest([3, 2, 1, 5, 6, 4], 2))
print(kth_largest([1], 1))



#! Brute force heap
# def kth_largest(nums, k):
    
#     heap = nums[:]
#     heapq.heapify(heap)    
    
#     # [1,2,3,4,5,6]
#     array = []
    
#     while heap:
#         array.append(heapq.heappop(heap))
        
        
#     return array[-k]

# print(kth_largest([3, 2, 1, 5, 6, 4], 2))
# print(kth_largest([1], 1))



# ---------------------------------------------


##SECTION - Question 11: Build a Trie
class Trie():
    def __init__(self):
        self.children = {}
        self.is_end = False 
        
    def insert(self, word):
        pass 
    
    # if word is same return true 
    def search(self, word):
        pass 
    
    def starts_with(self, prefix):
        pass 
    
    
t = Trie()
t.insert("apple")
print(t.search("apple"))
print(t.search("app"))
print(t.starts_with("app"))
t.insert("app")
print(t.search("app"))
