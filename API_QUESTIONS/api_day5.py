

import psycopg2                              # lets Python talk to Postgres
from psycopg2 import pool                    # lets us keep connections ready to reuse
from psycopg2.extras import RealDictCursor   # gives rows back as dicts, not plain tuples
from flask import Flask, jsonify, request

app = Flask(__name__)

db_pool = pool.SimpleConnectionPool(1, 5, "dbname=study user=postgres password=xxx")


#* helper function 
def run(sql, params=()):
    # Borrow one phone line from the pool
    conn = db_pool.getconn()
    try:
        # A cursor is the pen that writes commands down the line
        cur = conn.cursor(cursor_factory=RealDictCursor)

        # Send the question to Postgres, with the blanks filled in safely
        cur.execute(sql, params)

        # Collect the answers into a list of dicts: [{"id": 1, "username": "mateo"}]
        # If nothing came back, give an empty list []
        rows = cur.fetchall() if cur.description else []

        # Save any changes (needed for INSERT, UPDATE, DELETE)
        conn.commit()
        return rows
    
    finally:
        
        # Always hand the phone line back to the pool, even if something broke
        db_pool.putconn(conn)


#NOTE - this is server code!! so user sends a request and this is how the server responds 
@app.route("/posts/<int:post_id>/likes", methods=["POST"])
def like_post(post_id):
    
    #* If user_id is missing from the body, return {"error": "user_id is required"} with a 400.
    #The <> grabs a value from the link and hands it to your function as a parameter. This is the only way that data arrives automatically.
    # Way 2: the body (what the two lines do)
    # A POST request can carry extra data hidden alongside the URL, not inside it. Think of the URL as the address and the body as a note 
    # stapled to the request. Flask doesn't put the note into a parameter for you, so you read it yourself:
    data = request.get_json(silent=True) or {}
    user_id = data.get("user_id")
    
    # did client send over user_id 
    if not user_id:
        return jsonify({"error": "user_id is required"}), 400
    
    
    #* If the post doesn't exist, return {"error": "Post not found"} with a 404.
    if not run("SELECT id FROM posts WHERE id = %s", (post_id,)):
                return jsonify({"error": "Post not found"}), 404
        
        
    #* If the user doesn't exist, return {"error": "User not found"} with a 404.
    if not run("SELECT id FROM users WHERE id = %s", (user_id,)):
            return jsonify({"error": "User not found"}), 404
    
    
    #* If that user already liked that post, return {"error": "Already liked"} with a 409.
    if run("SELECT 1 FROM likes WHERE user_id = %s AND post_id = %s", (user_id, post_id)):
        return jsonify({"error": "Already liked"}), 409
    
    #* Otherwise, save the like and return {"post_id": ..., "likes": <new total likes for that post>} with a 201.    
    else:        
        run("INSERT INTO likes (user_id, post_id) VALUES (%s, %s)", (user_id, post_id)) 
        
        total = run("SELECT COUNT(*) AS likes FROM likes WHERE post_id = %s", (post_id,))[0]["likes"]
           
        return jsonify({"post_id": post_id, "likes": total}), 201