

# ===== ONE-TIME SETUP (do these in the terminal, not in Python) =====
# 1.) Write the CREATE TABLE commands in a .sql file (users, posts)
# 2.) Open Postgres: & "C:\Program Files\PostgreSQL\19\bin\psql.exe" -U postgres
# 3.) Make an empty database: CREATE DATABASE study;
# 4.) Go inside it (like cd for folders): \c study
# 5.) Run the file to build the tables: \i 'D:/VSCODE-project/2026-09-20_LLD/API_QUESTIONS/api_day3.sql'


# ===== IMPORTS =====
import psycopg2                              # lets Python talk to Postgres
from psycopg2 import pool                    # lets us keep connections ready to reuse
from psycopg2.extras import RealDictCursor   # gives rows back as dicts, not plain tuples


# ===== CONNECTION POOL =====
# A pool is a box of ready phone lines to the database.
# 1 = always keep at least 1 line open, 5 = never open more than 5.
# The string says: use the "study" database, log in as "postgres" with this password.
db_pool = pool.SimpleConnectionPool(1, 5, "dbname=study user=postgres password=YOUR_PASSWORD")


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
        rows = cur.fetchall() if cur.description else []

        # Save any changes (needed for INSERT, UPDATE, DELETE)
        conn.commit()
        return rows
    finally:
        # Always hand the phone line back to the pool, even if something broke
        db_pool.putconn(conn)

## NOTE Part 2 

from flask import Flask, jsonify 
app = Flask(__name__)

@app.route("/users/<int:user_id>/posts", methods=['GET'])
def get_user_posts(user_id):
    
    #* check if user exist 
    row = run("SELECT id, username FROM users WHERE id = %s", (user_id,))
    if not row:
        return jsonify({"error": "User not found"}), 404
    
    
    #* get the users post 
    user_row = run("SELECT id, user_id, title FROM posts WHERE user_id = %s", (user_id,))
    if not user_row:
        return jsonify({"error": "User has no post"}), 404
    
    return jsonify(user_row), 200





# this would output: {"error": "User not found"} CUZ we have not manually added any values in DB
if __name__ == "__main__":
    app.run(debug=True)