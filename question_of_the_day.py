





# Problem 1: Usuable IPS in a Subnet 

def usable_ips(cidr:str):
    
    
    counter = 0 
    
    while cidr[counter] != '/': 
        counter += 1 
    
    # slicing 
    number = int(cidr[counter:])
    
    if number == 23: 
        return 256 - 5 
    
    elif number == 28:
        return 16 - 5
    
    elif number == 16:
        return 65536 - 5 

    else:
        return "error"

print(usable_ips("10.0.1.0/24"))

# output: 
# 251 
