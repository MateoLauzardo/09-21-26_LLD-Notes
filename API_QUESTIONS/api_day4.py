
import psycopg2                              # lets Python talk to Postgres
from psycopg2 import pool                    # lets us keep connections ready to reuse
from psycopg2.extras import RealDictCursor   # gives rows back as dicts, not plain tuples
from flask import Flask, jsonify, request

app = Flask(__name__)


# ===== CONNECTION POOL =====
# A pool is a box of ready phone lines to the database.
# 1 = always keep at least 1 line open, 5 = never open more than 5.
# The string says: use the "study" database, log in as "postgres" with this password.
db_pool = pool.SimpleConnectionPool(1, 5, "dbname=study user=postgres password=xxx")


# ===== run() HELPER =====
# run() is the messenger between Python and Postgres.
# sql    = the question, with %s as blanks, e.g. "SELECT ... WHERE id = %s"
# params = the answers that fill the blanks, as a tuple, e.g. (user_id,)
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
        if cur.description:
            rows = cur.fetchall() 
        else:
            rows = []

        # Save any changes (needed for INSERT, UPDATE, DELETE)
        conn.commit()
        
        return rows
    
    finally:
        # Always hand the phone line back to the pool, even if something broke
        db_pool.putconn(conn)



##SECTION - How REST would look like 
#* @app.route("/users/<int:user_id>", methods=["PATCH"])
#* def update_user(user_id):
#*     data = request.get_json()   # {"username": "newname"}


# how RPC style looks like
@app.route("/renameUser", methods=['POST'])
def rename_user():
    
    data = request.get_json() or {} # {"user_id": 1, "username": "newname"}
    user_id = data.get("user_id") 
    username = data.get("username")
    
    #* make a querey to see if user ID exist 
    #* if so grab name and change it to username 
    
    if user_id is None or username is None:
        return jsonify ({"error":"user_id or username missing"}), 400
    
    # query 1 -> [{"id": 1}]  
    ##NOTE "%s" is basically place holder for value to be plugged in. 
    #* grab ID 
    row_id = run("SELECT id FROM users WHERE id = %s", (user_id,))
    
    
    # if empty list 
    #* check if ID has anything
    if not row_id:
        return jsonify({"error":"user not found"}), 404
    
    
    #query 2 ->
    #* check  if names is taken besides the version we are changing
    row_name_check = run("SELECT id FROM users WHERE username = %s AND id != %s",(username, user_id))
    
    if row_name_check:
        return jsonify({"error":"name already taken"}), 409

    
    
    # query 3
    #* update name and return 
    rows = run("UPDATE users SET username = %s WHERE id = %s RETURNING *", (username, user_id))
    return jsonify(rows[0]), 200
    
    
    
        
    
    
    
client = app.test_client()

tests = [
    {"user_id": 1, "username": "squidward"},   # expect 200
    {"user_id": 9, "username": "x"},           # expect 404
    {"user_id": 1, "username": "patrick"},     # expect 409
    {"user_id": 1},                            # expect 400
    {"user_id": 1, "username": "squidward"},   # expect 200, not 409
]
for body in tests:
    r = client.post("/renameUser", json=body)
    print(r.status_code, r.get_json())