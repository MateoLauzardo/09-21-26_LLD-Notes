
##NOTE Question 1.) 

# Write a route for GET /hello that runs a function hello(). 
# The function responds with the JSON {"message": "Hello, world!"}.



# jsonfiy is a function from the flask package -> It takes Python data (usually a dict or list), converts it to JSON
from flask import Flask, jsonify

# an Instance / object for Flask
app = Flask(__name__)

# write a route -> a route is a url path that flask connect to a python function. when someon visits path flask runs the function and sends back what it retunrs 
@app.route("/hello", methods=["GET"])
def hello():
    return jsonify({"message": 'Hello, world!'})


client = app.test_client()
response = client.get("/hello")
# print(response.status_code)
# print(response.get_json())

# output 
# 200
# {'message': 'Hello, world!'}


# -------------------------------------------
    


## NOTE Question 2.)

# Write a route that runs a function that takes in a parameter. 
# The route has an ID we are grabbing from and putting into our 
# function

from flask import Flask, jsonify

app = Flask(__name__)

post = {
    1: {"userId": 1, "id": 1, "title": "My first post"},
    2: {"userId": 2, "id": 2, "title": "Learning HTTP"}
}


                   # this says we need an INT inside the route
@app.route("/posts/<int:post_id>", methods=['GET'])
def get_post(post_id):
    
    # simulating a DB search and return 
    if post_id in post:
        return jsonify(post[post_id])
    
    else:
        return jsonify({'error': 'Post not found'}), 404
 

client = app.test_client()

response = client.get("/posts/1")
# print(response.status_code)
# print(response.get_json())

response = client.get("/posts/7")
# print(response.status_code)
# print(response.get_json())


# output 
# 200
# {'id': 1, 'title': 'My first post', 'userId': 1}
# 404
# {'error': 'Post not found'}


# -------------------------------------------

## NOTE Question 3.)

# write a route for where you need to return every value from the 


from flask import Flask, jsonify

app = Flask(__name__)

# a plain hashmap / dictionary 
posts = {
    1: {"userId": 1, "id": 1, "title": "My first post"},
    2: {"userId": 2, "id": 2, "title": "Learning HTTP"}
}

@app.route("/posts", methods=['GET'])
def get_all_post():
    
    answer = [] 
    
    for key, value in posts.items():
        answer.append(value)
        
    return jsonify(answer)


client = app.test_client()
response = client.get("/posts")
print(response.status_code)
print(response.get_json())

# 200
# [{'id': 1, 'title': 'My first post', 'userId': 1}, {'id': 2, 'title': 'Learning HTTP', 'userId': 2}]



# -------------------------------------------


## NOTE Question 4.) 