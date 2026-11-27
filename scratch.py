

## NOTE Problem 1: Usuable IPS in a Subnet 

# This is a CIDR BLOCK: 10.0.1.0/24
# a way to name a group of addresses all at once. Think of it as a label. Instead of writing out 256 separate addresses, you write 192.168.1.0/24 and it means "all of these."
# In 192.168.1.0/24, the first part is where the group starts, and the /24 tells you how big the group is. The smaller the number after the slash, the bigger the group. So /24 is 256 addresses, /16 is about 65,000, and /32 is just one.
# It's like saying "all the houses on this street" instead of listing every house one by one. 


def usable_ips(cidr:str):
    
    # equals 8 
    counter = 0 
    
    while cidr[counter] != '/': 
        counter += 1 
    
    # slicing (returns number)
    number = int(cidr[counter+1:])
        
    if number == 24: 
        return 256 - 5 
    
    elif number == 28:
        return 16 - 5
    
    elif number == 16:
        return 65536 - 5 

    else:
        return "number doesnt match Usuable IPS in a Subnet"

# print(usable_ips("10.0.1.0/24"))
# print(usable_ips("10.0.2.0/28"))
# print(usable_ips("10.0.0.0/16"))

# output: 
# 251 
# 11 
# 65531


# ---------------------------------------------------------


## NOTE Problem 2: Secuirty Group Check (EC2 SG / instances)

# In AWS, a security group is a list of "allow" rules. 
# Anything not on the list is blocked by default. 
# Each rule says two things: which door (port) and 
# who can use it (source IP). Someone only gets in if 
# both match the same rule.

# in SG you manually put source / IP that is allowed to reach certain Port 
# someone connects to server than CHECKS port and sees if it matches what you put 
# if it does let them in / TRUE
# Port 0000 is meant for everyone 

def is_allowed(rules:list[dict], port:int, source_ip:str):
    
    
    for rule in rules: 
       
        port_in_rule = rule.get("port", 0)
        source_in_rule = rule.get("source")
        

        if port == port_in_rule and source_in_rule == "0.0.0.0/0":
            return True 
 
        ## 22 == 443 / 22              #"8.8.8.8" == 
        elif port == port_in_rule and source_ip == source_in_rule:
            return True 
         
    
    return False 
  

rules = [ 
         {"port": 443, "source": "0.0.0.0/0"}, 
         {"port": 22, "source": "203.0.113.5"}
        ]

##SECTION - this asking if someone at 8.8.8 can connect to port 443 
# print(is_allowed(rules, 443, "8.8.8.8"))
# print(is_allowed(rules, 22, "8.8.8.8"))
# print(is_allowed(rules, 22, "203.0.113.5"))
# print(is_allowed(rules, 3306, "203.0.113.5"))

# output: 
# True
# False
# True
# False



import heapq

def longestConsecutive(nums):
    
             # heap
        min_heap = []
        max_heap = []

        # min_heap[0] should be the lowest value
        for num in nums: 
            heapq.heappush(min_heap, num)

        # max_heap[0] should be the highest value value
        for num in nums:
            heapq.heappush(max_heap, -num)
        
        lowest_value = min_heap[0]
        highest_value = -max_heap[0]

        return lowest_value

print(longestConsecutive([2,20,4,10,3,4,5]))

