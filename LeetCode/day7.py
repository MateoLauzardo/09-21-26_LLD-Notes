



#SECTION - Question 1: Valid Brackets / stack
def is_valid(s):
    
    stack = []
    
    brackets = "}])"
    
    for char in s:
        
               
        if char in brackets:
            
            if char == ")":
                if stack and stack[-1] == "(":
                    stack.pop()
                else:
                    return False 
                
            if char == "}":
                if stack and stack[-1] == "{":
                    stack.pop()
                else:
                    return False
                
            if char == "]":
                if stack and stack[-1] == "[":
                    stack.pop() 
                else:
                    return False
        
        else:
            stack.append(char)
            
            
    return len(stack) == 0     
# print(is_valid("()[]{}"))
# print(is_valid("(]"))        
    



#SECTION - Question 2: Repeated Value / array & hasing & set 
def has_duplicate(nums):
    
    hashmap = {} 
    
    # {1: 2, 2: 1, 3: 1}
    for num in nums:
        if num in hashmap:
            hashmap[num] +=1 
        else:
            hashmap[num] = 1
    
    for key, value in hashmap.items():
        if value > 1:
            return True

    return False 
# print(has_duplicate([1, 2, 3, 1]))
# print(has_duplicate([1, 2, 3]))



#FIXME - Question 3: Insert Position / Binary search 
#!SECTION - Issue was thought it was a two pointer question (it works BUT time complex is o(n) we want o(log n)
def search_insert(nums, target):
    
    left = 0 
    right = len(nums) - 1
    
    while left <= right: 
        middle = (left + right) // 2 
        
        # found index 
        if nums[middle] == target:
            return middle 
        
                
        elif nums[middle] < target:
            left = middle + 1 
        
        
        else:
            right = middle - 1   


    return left 
# print(search_insert([1, 3, 5, 6], 5))
# print(search_insert([1, 3, 5, 6], 2))




#SECTION - Question 4: Sums of Consecutive Elements / sliding window 
def consecutive_sums(nums, k):
    
    window = sum(nums[:k])
    
    answer = [] 
    
    answer.append(window)
    
    for i in range(k, len(nums)):
        
        # add new value 
        window += nums[i]
        
        # remove old value 
        window -= nums[i-k]
        
        # condition
        answer.append(window) 
        
    
    return answer       
# print(consecutive_sums([1, 2, 3, 4, 5], 3))
# print(consecutive_sums([4], 1))        




#SECTION - Question 5: Palindrome Check / two pointer 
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



#SECTION - Question 6: Pair That Adds Up / hashmap 
def two_sum(nums, target):
    
    hashmap = {}
    
    for key, num in enumerate(nums):
        
        dif = target - num
        
        # we have our two values 
        if dif in hashmap:
            return [hashmap[dif], key]
        
        else:
            hashmap[num] = key 
# print(two_sum([2, 7, 11, 15], 9))
# print(two_sum([3, 2, 4], 6))



#SECTION - Question 7: Remove Adjacent Pairs / stack
def remove_duplicates(s):
    
    stack = []
    
    # [a.b.b.a.c.a]
    for char in s:
    
        if stack and stack[-1] == char:
            stack.pop() 
            
        else:
            stack.append(char)
    
        
    return stack  
# print(remove_duplicates("abbaca"))
# print(remove_duplicates("azxxzy"))
        
            

#SECTION - Question 8: Integer Square Root / binary search / o(log n)
def my_sqrt(x):
    
    left = 0 
    right = x
    
    
    while left <= right:
        middle = (left + right) // 2 
        
        
        if middle * middle == x:
            return middle 
        
        elif middle * middle > x:
            right = middle - 1 
        
        else:
            left = middle + 1 
    
    # rounded down to the nearest int 
    return right
# print(my_sqrt(8))
# print(my_sqrt(16))        

        

#SECTION - Question 9: Pair in a Sorted List / o(n) / o(1) space -> two pointer 
def find_pair(nums, target):
    
    left = 0 
    right = len(nums) -1 

    
    while left < right:
        
        total = nums[left] + nums[right] 
        
        if total == target:
            return [left, right]
        
        elif total < target:
            left += 1
            
        else:
            right -= 1 


    return []
# print(find_pair([1, 2, 4, 6, 10], 8))
# print(find_pair([1, 3, 5], 10))




#FIXME - Review
##!SECTION - Question 10: Shortest Subarray With Enough Sum / sliding window -> (trouble understanding)
# Time: O(n)
# Space: O(1)
def min_lengths(nums, target):
    
    left = 0 
    window = 0 
    best = float("inf")   # s== infinity ; It's used as a starting value when you're looking for the smallest answer:
                          # Starting at infinity guarantees the first real answer always wins, because anything is smaller than infinity.

                            
                            
    for right in range(len(nums)):
        
        window += nums[right]
        
        while window >= target:
            best = min(best, right - left + 1)
            
            # than you shrink the window 
            window -= nums[left]
            left += 1
            
    
    # if still inf than there was njo instance of window >= 
    if best == float("inf"):
        return 0 
    
    else:
        return best 



#! o(n^2) brute force
def min_length(nums, target):
    
    k = 1 
    
    while k <= len(nums): 
        
        window = sum(nums[:k]) 
        
        
        if window >= target:
            return k 
        
        
        for i in range(k, len(nums)):
            
            # add value 
            window += nums[i]
            
            # remove value 
            window -= nums[i-k]
            
            # condition 
            if window >= target:
                return k 
    

        k += 1
        
    
    return 0 

print(min_length([2, 3, 1, 2, 4, 3], 7))
print(min_length([1, 1, 1], 10))