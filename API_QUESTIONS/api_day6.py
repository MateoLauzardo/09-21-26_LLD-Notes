

import psycopg2                              # lets Python talk to Postgres
from psycopg2 import pool                    # lets us keep connections ready to reuse
from psycopg2.extras import RealDictCursor   # gives rows back as dicts, not plain tuples
from flask import Flask, jsonify, request


# instance for flask 
app = Flask(__name__)

# pool / connection to DB / we are creating an instance / pool is a module and Simple is a class inside from it -> this makes this varaible an object 
db_pool = pool.SimpleConnectionPool(1, 5, "dbname=lld user=postgres password=xxx")



# params is your actual SQL parameters => "%"
def run(sql, params=()):
    
    # grabs objects and uses getconn method which -> lends you an open database connection from the pool
    conn = db_pool.getconn()

    
    try:
        # uses con instance to Get a cursor/method (the pen for sending SQL); RealDictCursor makes rows come back as dicts
        cur = conn.cursor(cursor_factory=RealDictCursor)

        # uses the execute method in DB using the SQL passed through
        cur.execute(sql, params)

        # Collect the answers into a list of dicts: [{"id": 1, "username": "mateo"}]
        # If nothing came back, give an empty list []
        if cur.description:
            rows = cur.fetchall() 
        else:
            rows = []


        # Save any changes (needed for INSERT, UPDATE, DELETE)
        conn.commit()

        
        return rows
    
    
    
    finally:
        # grabs object and uses its method to shut down connection
        db_pool.putconn(conn)

        
    
@app.route('/posts/<int:post_id>/comments',methods=["POST"])
def add_comment(post_id):
    
    data = request.get_json(silent=True) or {}
    text = data.get("text") #* the request that triggers route contains text 
    

    
    #* A post that doesn't exist
    #* selected id from post where id = post_id
    check_id = run(
        "SELECT id from posts WHERE id = %s",
        (post_id,)
    )
    
    
    if not check_id:
        return jsonify({"error": "Post not found"}),404
    
    
    
    #* Missing text
    if not text or not text.strip():
        return jsonify({"error": "Comment text is required"}), 400
    
        
    
    # [{"id": 4, "postId": 1, "text": "Great post!"}]                                                 
    add_comment = run(
        'INSERT INTO comments (post_id, text) VALUES (%s, %s) RETURNING id, post_id AS "postId", text',
        (post_id, text))    
    
    

    message1 = add_comment[0]
    return jsonify(message1), 201
        



@app.route('/posts/<int:post_id>/comments',methods=["GET"])
def get_comments(post_id):
    
    #* want to check if post_id is even reeal
    check_id = run(
        "SELECT id from posts WHERE id = %s",
         (post_id,)
    )
    
    
    if not check_id:
        return jsonify({"error": "Post not found"}),404



    # we are grabbing so much because we want the return to include everything 
    comment = run(
        'SELECT id, post_id AS "postId", text FROM comments WHERE post_id = %s',
        (post_id,)
    )
    
    
    # we want to entire list of dict not just one 
    return jsonify(comment), 200





# print(run("SELECT * FROM users")) # -> [RealDictRow({'id': 1, 'name': 'spongebob'}), RealDictRow({'id': 2, 'name': 'patrick'})]