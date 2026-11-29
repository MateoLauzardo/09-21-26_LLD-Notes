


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
print(response.status_code)
print(response.get_json())

response = client.put("/posts/9", json={"title": "Hello"})
print(response.status_code)
print(response.get_json())

response = client.put("/posts/2", json={})
print(response.status_code)
print(response.get_json())


# output 
# 200
# {'id': 1, 'title': 'My updated post', 'userId': 1}
# 404
# {'error': 'Post not found'}
# 400
# {'error': 'Title is required'}