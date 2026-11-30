


## NOTE question 1.)


from flask import Flask, jsonify, request

# flask instance
app = Flask(__name__)

# pool / fake DB
posts = {
    1: {"userId": 1, "id": 1, "title": "My first post"},
    2: {"userId": 2, "id": 2, "title": "Learning HTTP"}
}

# write a route for updating something that already exist. 
# * Respond with {"error": "Post not found"} and status 404 if the post doesn't exist.
# * Respond with {"error": "Title is required"} and status 400 if the body has no "title".
# * Otherwise, change the post's title and respond with the updated post.

@app.route("/posts/<int:post_id>", methods = ['PUT'])
def update_post(post_id):
    
    # {"title": "My updated post"}
    data = request.get_json()
    
    # post doesnt exist
    if post_id not in posts:
        return jsonify({"error":"Post not found"}), 404
    
    # if the request has no data 
    elif not data:
        return jsonify({"error":"Title is required"}), 400
    
    # the data's key doesnt equal title 
    for key, value in data.items():
        if key == "title":
            break 
        else:
            return jsonify({"error":"Title is required"}), 400

     
    # {"userId": 1, "id": 1, "title": "My first post"}
    ids_data = posts[post_id]
        
    # changes the value from ids_data to the value from data 
    ids_data["title"] = data["title"]

    # return the whole new line as a whole 
    return ids_data 


client = app.test_client()

response = client.put("/posts/1", json={"title": "My updated post"})
# print(response.status_code)
# print(response.get_json())

response = client.put("/posts/9", json={"title": "Hello"})
# print(response.status_code)
# print(response.get_json())

response = client.put("/posts/2", json={})
# print(response.status_code)
# print(response.get_json())


# output 
# 200
# {'id': 1, 'title': 'My updated post', 'userId': 1}
# 404
# {'error': 'Post not found'}
# 400
# {'error': 'Title is required'}



# ----------------------------------------------------------------


## NOTE question 2.) 

from flask import Flask, jsonify, request 

app = Flask(__name__)


# our pool for users 
users = {
    1: {"id": 1, "username": "spongebob"},
    2: {"id": 2, "username": "patrick"}
}

# our pool for posts
posts = {
    1: {"userId": 1, "id": 1, "title": "Krabby Patty secrets"},
    2: {"userId": 2, "id": 2, "title": "Living under a rock"},
    3: {"userId": 1, "id": 3, "title": "Jellyfishing tips"}
}



# route -> "for user 1, get their posts."
# * if user_id is not in users, respond with {"error": "User not found"}, 404
# * Otherwise, respond with a list of only that user's posts.
# * Every user, may not have a post. If no post return {"error": "User has no post"}
@app.route("/users/<int:user_id>/posts", methods = ['GET'])
def get_user_posts(user_id):
    
    # checking keys NOT values 
    if user_id not in users:
        return jsonify({"error": "User not found"}), 404 
    
    else:
        answer = [] 
        
        # post_value equals whole hashmap 
        for post_key, post_value in posts.items(): 
            if post_value['userId'] == user_id:
                answer.append(post_value)
            
        # if user has no post 
        if not answer:
            return jsonify({"error": "User has no post"}), 404

            
        # list of all post 
        return jsonify(answer),200
            





client = app.test_client()

# output 1
response = client.get("/users/1/posts")
# print(response.status_code)
# print(response.get_json()) # get the output of routes method

# # output 2
# response = client.get("/users/5/posts")
# print(response.status_code)
# print(response.get_json())


## NOTE: example output: 
# 200
# [{'id': 1, 'title': 'Krabby Patty secrets', 'userId': 1}, {'id': 3, 'title': 'Jellyfishing tips', 'userId': 1}]
# 404
# {'error': 'User not found'}


# ----------------------------------------------------------------


from flask import Flask, jsonify, request

app = Flask(__name__)

# pool Database 
users = {
    1: {"id": 1, "username": "spongebob"},
    2: {"id": 2, "username": "patrick"}
}

@app.route("/users", methods = ['POST'])
def create_user():
    
    # {"username": "squidward"}
    data = request.get_json()
    
    
    # if no data was given
    if not data: 
        return jsonify({"error": "username required"}), 400
    
    # grab username from data 
    else:
        username_data = data['username']
    

    
    # if user already in DB 
    for user in users.values():
        
        if username_data == user["username"]: 
            return jsonify({'error': 'Username already taken'}), 409
    
    # add user to db 
    else:
        
        count = max(users, default=0) + 1
        
        #! the same data from {"username": "squidward"}
        data['id'] = count 
        
        # adds to DB 
        users[count] = data
        
        return jsonify(data), 201

    
    
client = app.test_client()

response = client.post("/users", json={"username": "squidward"})
print(response.status_code)
print(response.get_json())

response = client.post("/users", json={"username": "spongebob"})
print(response.status_code)
print(response.get_json())

response = client.post("/users", json={})
print(response.status_code)
print(response.get_json())

response = client.post("/users", json={"username": "patrick"})
print(response.status_code, response.get_json())

response = client.post("/users", json={"username": "squidward"})
print(response.status_code, response.get_json())
print(users)

# output
# 201
# {'id': 2, 'username': 'squidward'}
# 409
# {'error': 'Username already taken'}
# 400
# {'error': 'Username is required'}