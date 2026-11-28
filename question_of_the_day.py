


def describe_status(code:int):
    
    if code == 200: 
        print("200 OK: The request worked!")
        
    elif code == 404:
        print("404 Not Found: The server couldn't find what you asked for!") 
        
    elif code == 500:
            print("500 Internal Server Error: Something broke on the server!") 
            
    else:
        print("Unknown status code!") 
    

# describe_status(200)
# describe_status(404)
# describe_status(500)
# describe_status(123)


def find_protocol(protocols:dict, task:str):
    
    
    # ['web pages', 'domain names', 'sending email', 'file transfer']
    # ['HTTP', 'DNS', 'SMTP', 'FTP']
    for key, value in protocols.items():
        

        if key == task:
            return f"Use {value} for {key}"

    return "No protocol found for that task!"


protocols = {"web pages": "HTTP", "domain names": "DNS", "sending email": "SMTP", "file transfer": "FTP"}
print(find_protocol(protocols, "domain names"))
print(find_protocol(protocols, "video games"))
print(find_protocol(protocols, "web pages"))

# Use DNS for domain names
# No protocol found for that task!
# Use HTTP for web pages