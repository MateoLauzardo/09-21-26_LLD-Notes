

# Question 1: Valid Brackets
def is_valid(s):
    
    stack = []
    
    
    for char in s:
        
        if char in ")}]":
            
            if not stack:
                return False 
            
            elif char == ")":
                if stack[-1] == "(":
                    stack.pop()
                else:
                    return False 
                    
            elif char == "]":
                if stack[-1] == "[":
                    stack.pop()
                else:
                    return False 

            elif char == "}":
                if stack[-1] == "{":
                    stack.pop()
                else:
                    return False 
            
            
        else:
            stack.append(char)
            
        
    return len(stack) == 0 
# print(is_valid("()[]{}"))
# print(is_valid("(]"))


# Question 2: Repeated Value
def has_duplicate(nums):
    
    hashset = set()
    
    for num in nums:
        if num in hashset:
            return True 
        else:
            hashset.add(num)
            
    return False 

# print(has_duplicate([1, 2, 3, 1]))
# print(has_duplicate([1, 2, 3]))



# Question 3: Insert Position
# sorted array nums -> o(log n) (binary search)
def search_insert(nums, target):
    
    left = 0
    right = len(nums) -1 
    
    while left <= right:
        middle = (left + right) // 2 
        
        if nums[middle] == target:
            return middle 
        
        elif nums[middle] < target:
            left = middle + 1 
            
        else:
            right = middle - 1 
    
    # if target is not found return where target would be placed 
    return left         
# print(search_insert([1, 3, 5, 6], 5))
# print(search_insert([1, 3, 5, 6], 2))



# Question 4: Best Sum of Consecutive Elements
# sliding window 
def max_sum_subarray(nums, k):
    
    # your first window 
    window = nums[:k] 
    
    window_sum = sum(window)
    
    # we will be updating this 
    largest_sum = window_sum
    
    # we will be starting from after first iteration
    for i in range(k, len(nums)):
        
        # add value 
        window_sum += nums[i]
        
        
        # remove old value 
        window_sum -= nums[i-k] 
        
        
        # condition 
        largest_sum = max(largest_sum, window_sum)
        
    
    return largest_sum
# print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
# print(max_sum_subarray([1, 2, 3], 2))




# Question 5: Palindrome Check 
# two pointer
def is_palindrome(s):
    
    left = 0 
    right = len(s) - 1
    
    while left <= right:
        
        if s[left] == s[right]:
            left += 1 
            right -= 1 
            
        else:
            return False 
        
    return True 
# print(is_palindrome("racecar"))
# print(is_palindrome("hello"))




# Question 6: Pair That Adds Up
# hashmap 
def two_sum(nums, target):
    
    hashmap = {}
    
    for key, value in enumerate(nums):
        
        looking_for = target - value 
        
        # if you found answer 
        if looking_for in hashmap:
            return [key, hashmap[looking_for]]

        else:
            hashmap[value] = key
#print(two_sum([2, 7, 11, 15], 9))
#print(two_sum([3, 2, 4], 6)) 




# Question 7: Remove Adjacent Pairs
#! review 
# stack question
def remove_duplicates(s):
    stack = [] 
    
    for char in s:
        
        # if there the length of stack is greater or = 2 (cuz we need to pop)
        if len(stack) >= 1 and char == stack[-1]:
            stack.pop() # remove the value b4 it 
            
    
        else:
            stack.append(char)

    # converts list of ["c", "a"] -> to ca
    return ("".join(stack))   
# print(remove_duplicates("abbaca"))





# Question 8: Integer Square Root
# returns the square root of x rounded down to the nearest integer
# we can get the closest value reach o(log x) by using binary search
def my_sqrt(x):
    
    left = 0 
    right = x 
    
    while left <= right:
        middle = (left + right) // 2
        
        sum_of_middle = middle * middle
        
        # pin point 
        if sum_of_middle == x:
            return middle 
        
        elif sum_of_middle < x:
            left = middle + 1 
            
        else:
            right = middle - 1 
        
        
    # the closest your going to get 
    return left - 1  
# print(my_sqrt(8))
# print(my_sqrt(16))
    
    



# Question 9: Pair in a Sorted List 
# two sum, hash, all to keep in mind is target may not be found so if not have a case for that []
def find_pair(nums, target):
    
    hashmap = {}
    
    for key, value in enumerate(nums):
        
        dif = target - value 
        
        if dif in hashmap:
            return [hashmap[dif], key]
        
        else:
            hashmap[value] = key
            
    return []
# print(find_pair([1, 2, 4, 6, 10], 8))
# print(find_pair([1, 3, 5], 10))






# Question 10: Shortest Subarray With Enough Sum
# sliding window 
# varaible sized window / NOT FIXED
#! review this 
def min_length(nums, target):
    
    left = 0 
        
    min_length = float("inf")
        
    total = 0 
    
    
    for right in range(len(nums)):     
        total += nums[right] 
        
        
        while total >= target:
            # the + 1 tricked me up 
            #Because subtracting leaves out the first item, and + 1 puts it back.
            # Example: for indexes 3, 4, 5, 5 - 3 = 2, but there are 3 items.
            min_length = min(min_length, (right - left) + 1) 
            total -= nums[left] 
            left += 1 
            
            
        
    if min_length == float("inf"):
        return 0
    else:
        return min_length
# print(min_length([2, 3, 1, 2, 4, 3], 7))
# print(min_length([1, 1, 1], 10))
    
    


# Question 11: First Unique Character
# o(n) complex 
def first_unique(s):

    hashmap = {}
    
    # {L:1, E:3, T:1, C:1, O:1, d:1}
    for char in s:
        if char in hashmap:
            hashmap[char] += 1
        else:
            hashmap[char] = 1
        
    
    # L, T, C, O, D
    answer = []   
    
    for key, value in hashmap.items():
        if value == 1:
            answer.append(key)
        
    
    # if there are NO instances than return -1
    if len(answer) < 1:
        return -1 


    # if there r do this 
    first_instance = answer[0]
    
    # answer 
    for key, value in enumerate(s):
        if value == first_instance:
            return key 
# print(first_unique("leetcode"))
# print(first_unique("aabb"))




# Question 12: Postfix Calculator
# stack question
def evaluate_postfix(tokens):
    
    stack = [] 
    
    for char in tokens:
        
        total = 0 

        
        if len(stack) >= 2 and char in "+*/-":
            
            
            
            if char == "+":
                a = int(stack.pop())
                b = int(stack.pop())
                total += (a+b)
                
                
            elif char == "-":
                a = int(stack.pop())
                b = int(stack.pop())
                total += (b-a)
                
            elif char == "/":
                a = int(stack.pop())
                b = int(stack.pop())
                total += (b//a)
                
                
            elif char == "*":
                a = int(stack.pop())
                b = int(stack.pop())
                total += (a*b)
                
            
            stack.append(total)        
        
                
        
        else:
            stack.append(char)
            
            
    return stack[0]
            
        



print(evaluate_postfix(["2", "1", "+", "3", "*"]))
print(evaluate_postfix(["4", "2", "/"]))