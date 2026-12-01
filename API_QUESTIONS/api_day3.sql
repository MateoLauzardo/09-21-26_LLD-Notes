
-- creating Table "name"
-- Than we create columns (each with a name and a type)

-- id	username
-- 1	mateo
-- 2	noah
CREATE TABLE users(
    id SERIAL PRIMARY KEY, username TEXT UNIQUE NOT NULL
);


-- id	user_id	  title
-- 1	1	      My first post
-- 2	1	      Learning SQL
CREATE TABLE posts(
    id SERIAL PRIMARY KEY, user_id INT REFERENCES users(id), title TEXT NOT NULL
);


