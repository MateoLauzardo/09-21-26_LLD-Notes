



##!SECTION - RULES: So the rule is: a single loop is O(n) only if each step is O(1).


##SECTION - Question 1: Maximum Sum Subarray of Size K
def max_sum_subarray(nums, k):
    window = sum(nums[:k]) # [2, 1, 5] ##!SECTION - YOU do prebuilt array when (like computing an initial sum)
    max_window = window

    for i in range(k, len(nums)):
        window += nums[i] - nums[i-k]
        max_window = max(max_window, window)
        
    return max_window

# print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
# print(max_sum_subarray([1, 2, 3], 2))



##SECTION -  Question 2: Count Subarrays With Average Above Threshold
# whose average is greater than or equal to threshold.
def count_subarrays(nums, k, threshold):
    
    answer_that_meet_threshold = 0 ##!SECTION - YOU do prebuilt array when (like computing an initial sum)
    window = sum(nums[:k])
    
    if window / k >= threshold:
        answer_that_meet_threshold += 1
    
    for i in range(k, len(nums)):
        window += nums[i] - nums[i-k]
        
        if window / k >= threshold:
            answer_that_meet_threshold += 1
            
        
    return answer_that_meet_threshold
    
# print(count_subarrays([2, 2, 2, 2, 5, 5, 5, 8], 3, 4))
# print(count_subarrays([1, 1, 1], 1, 2))


##SECTION -  Question 3: Duplicate Within Distance K
def has_nearby_duplicate(nums, k):
    
    
    # edge case 
    if k == 0:
        return False 
    
    window = set()
    
    for i in range(len(nums)):
            # window is full (size k+1): drop the oldest element
            if i > k:
                window.remove(nums[i - k - 1])

            # new element already in window -> duplicate within distance k
            if nums[i] in window:
                return True

            # if not in than add it 
            window.add(nums[i])

    return False
    
# print(has_nearby_duplicate([1, 2, 3, 1], 3))
# print(has_nearby_duplicate([1, 2, 3, 1, 2, 3], 2))



##SECTION - Question 4: Maximum Vowels in a Window
def max_vowels(s, k):
    
    vowels = "aeiou"
    window = s[:k] # string 
    max_vowel_amount = 0 
    
    count = 0
    
    for char in window: 
        
        if char in vowels:
            count += 1
            
    max_vowel_amount = max(max_vowel_amount, count)
    
    # you arent even setting up a window just a counter 
    for i in range(k, len(s)):
        
        # remove 
        if s[i - k] in vowels:
            count -= 1
            
           
        # add 
        if s[i] in vowels:
            count += 1
        
                    
        max_vowel_amount = max(max_vowel_amount, count)
        
        
    return max_vowel_amount


print(max_vowels("abciiidef", 3))
print(max_vowels("leetcode", 3))