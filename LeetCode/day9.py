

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



