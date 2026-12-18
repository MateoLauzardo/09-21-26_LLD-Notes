

##SECTION - Question 12: Maximum Sum of Distinct Subarray
def max_distinct_sum(nums, k):


            
    max_total = 0 # 10 
    window = nums[:k] # [1,5,4]
    
    
    # {1:1, 5:1, 4:1}
    hashmap1 = {}
    
    for value in window: 
        
        if value in hashmap1:
            hashmap1[value] += 1
        else:
            hashmap1[value] = 1    
            
    
    if len(hashmap1) == k:
        max_total = max(max_total, sum(hashmap1.keys()))
    else:
        pass
    


    for x in range(k, len(nums)):
        
     
        # remove value / deincrement
        hashmap1[nums[x-k]] -= 1
        
        if hashmap1[nums[x-k]] == 0:
            hashmap1.pop(nums[x-k])
        
        
        # add value -> (if there is a same value just skip doesnt count) 
        if nums[x] in hashmap1:
            hashmap1[nums[x]] += 1
        else:
            hashmap1[nums[x]] = 1    
                    
        
        # conditon
        if len(hashmap1) == k:
            max_total = max(max_total, sum(hashmap1.keys()))
        else:
            pass
        
        
    
    return max_total 


# print(max_distinct_sum([1, 5, 4, 2, 9, 9, 9], 3))
# print(max_distinct_sum([4, 4, 4], 3))



##SECTION - Question 13: Count Windows With Sum Less Than Target
def count_small_windows(nums, k, target):
    
    count = 0 
    
    window = nums[:k]
    
    if sum(window) < target:
        count += 1
    
    for i in range(k, len(nums)):
        
        # add value 
        window.append(nums[i])
        
        # remove value 
        window.remove(nums[i-k])
        
        # condtion    
        if sum(window) < target:
            count += 1
            
        
    return count 


# print(count_small_windows([1, 2, 3, 4, 5], 2, 6))
# print(count_small_windows([10, 20, 30], 2, 5))




##SECTION - Question 14: Maximum Number of Vowels Per Window
def vowel_counts(s, k):
    

    answer = [] # list of # of vowels in each sub 
    count = 0 
    window = s[:k]    
    vowels = "aeiou"
    

    for char in window:
        if char in vowels:
            count += 1 
            
    answer.append(count)             
    
    
    
    ##SECTION - problem is that you can remove value from string or add 
    for x in range(k, len(s)):
        
        
        # remove old 
        if s[x-k] in vowels:
            count -= 1
        
        
        # condition
        if s[x] in vowels:
            count += 1
            
        answer.append(count) 
        
        
    return answer 




print(vowel_counts("abcde", 2))
print(vowel_counts("aei", 3))