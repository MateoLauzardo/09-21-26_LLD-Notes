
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
# print(response.status_code)
# print(response.get_json())

# 200
# [{'id': 1, 'title': 'My first post', 'userId': 1}, {'id': 2, 'title': 'Learning HTTP', 'userId': 2}]



# -------------------------------------------


## NOTE Question 4.) 

from flask import Flask, jsonify, request

app = Flask(__name__)


posts = {
    1: {"userId": 1, "id": 1, "title": "My first post"},
    2: {"userId": 2, "id": 2, "title": "Learning HTTP"}
}

# response
@app.route("/posts", methods=["POST"])
def create_post():
    
    # when you are working with POST, the data the user 
    # sends arrives in request body. You pull it out with 
    # flask request object. Request and response 
    # json={"userId": 1, "title": "APIs are fun"})
    data = request.get_json()
    
    if not data:
        return jsonify({"Error": "No data"}), 400
    
    # checks if titels are in the response (if so we can add it to db)
    if "userId" in data and "title" in data:
    
        
        for post in posts.values():
            # duplicate checking    
            if post["userId"] == data["userId"] and post['title'] == data['title']:
                return jsonify({"Error": "This post already exist"}), 409
            
        
        # add value into DB            
        new_index = max(posts) + 1
        data["id"] = new_index
        posts[new_index] = data
                    
        return jsonify(data), 201    
        
    
    else:
        return jsonify({'error': 'Title is required'}), 400
    
            
            


client = app.test_client()

# request 
response = client.post("/posts", json={"userId": 1, "title": "APIs are fun"})
print(response.status_code)
print(response.get_json())

response = client.post("/posts", json={"userId": 1})
print(response.status_code)
print(response.get_json())

# 201
# {'id': 3, 'title': 'APIs are fun', 'userId': 1}
# 400
# {'error': 'Title is required'}