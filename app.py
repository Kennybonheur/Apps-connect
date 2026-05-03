from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from configuration import get_db
import os

app = Flask(__name__, template_folder=os.path.dirname(os.path.abspath(__file__)))
CORS(app)

# ==================== SERVE MAIN PAGE ====================
@app.route('/')
def index():
    return render_template('index.html')

# ==================== USERS ENDPOINTS ====================
@app.route('/api/users', methods=['GET'])
def get_users():
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name FROM users")
        users = cursor.fetchall()
        conn.close()
        return jsonify([{'id': u[0], 'name': u[1]} for u in users])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users', methods=['POST'])
def add_user():
    try:
        data = request.json
        name = data.get('name')
        if not name:
            return jsonify({'error': 'Name is required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (name) VALUES (%s)", (name,))
        conn.commit()
        conn.close()
        return jsonify({'message': 'User added successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    try:
        data = request.json
        name = data.get('name')
        if not name:
            return jsonify({'error': 'Name is required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET name=%s WHERE id=%s", (name, user_id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'User updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM users WHERE id=%s", (user_id,))
        conn.commit()
        # Reset auto_increment
        cursor.execute("ALTER TABLE users AUTO_INCREMENT = 1")
        conn.commit()
        conn.close()
        return jsonify({'message': 'User deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== PROFILES ENDPOINTS ====================
@app.route('/api/profiles', methods=['GET'])
def get_profiles():
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, user_id, age, city FROM profiles")
        profiles = cursor.fetchall()
        conn.close()
        return jsonify([{'id': p[0], 'user_id': p[1], 'age': p[2], 'city': p[3]} for p in profiles])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/profiles', methods=['POST'])
def add_profile():
    try:
        data = request.json
        user_id = data.get('user_id')
        age = data.get('age')
        city = data.get('city')
        
        if not all([user_id, age, city]):
            return jsonify({'error': 'All fields are required'}), 400
        
        # Check if user exists
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE id = %s", (user_id,))
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'User does not exist'}), 400
        
        cursor.execute("INSERT INTO profiles (user_id, age, city) VALUES (%s, %s, %s)", (user_id, age, city))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Profile added successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/profiles/<int:profile_id>', methods=['PUT'])
def update_profile(profile_id):
    try:
        data = request.json
        user_id = data.get('user_id')
        age = data.get('age')
        city = data.get('city')
        
        if not all([user_id, age, city]):
            return jsonify({'error': 'All fields are required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE profiles SET user_id=%s, age=%s, city=%s WHERE id=%s", (user_id, age, city, profile_id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Profile updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/profiles/<int:profile_id>', methods=['DELETE'])
def delete_profile(profile_id):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM profiles WHERE id=%s", (profile_id,))
        conn.commit()
        # Reset auto_increment
        cursor.execute("ALTER TABLE profiles AUTO_INCREMENT = 1")
        conn.commit()
        conn.close()
        return jsonify({'message': 'Profile deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== POSTS ENDPOINTS ====================
@app.route('/api/posts', methods=['GET'])
def get_posts():
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id, user_id, text, likes FROM posts")
        posts = cursor.fetchall()
        conn.close()
        return jsonify([{'id': p[0], 'user_id': p[1], 'text': p[2], 'likes': p[3]} for p in posts])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts', methods=['POST'])
def add_post():
    try:
        data = request.json
        user_id = data.get('user_id')
        text = data.get('text')
        likes = data.get('likes', 0)
        
        if not all([user_id, text]):
            return jsonify({'error': 'User ID and text are required'}), 400
        
        # Check if user exists
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM users WHERE id = %s", (user_id,))
        if not cursor.fetchone():
            conn.close()
            return jsonify({'error': 'User does not exist'}), 400
        
        cursor.execute("INSERT INTO posts (user_id, text, likes) VALUES (%s, %s, %s)", (user_id, text, likes))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Post added successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

        return jsonify({'message': 'Post added successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<int:post_id>', methods=['PUT'])
def update_post(post_id):
    try:
        data = request.json
        user_id = data.get('user_id')
        text = data.get('text')
        likes = data.get('likes', 0)
        
        if not all([user_id, text]):
            return jsonify({'error': 'User ID and text are required'}), 400
        
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE posts SET user_id=%s, text=%s, likes=%s WHERE id=%s", (user_id, text, likes, post_id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Post updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/posts/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    try:
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM posts WHERE id=%s", (post_id,))
        conn.commit()
        # Reset auto_increment
        cursor.execute("ALTER TABLE posts AUTO_INCREMENT = 1")
        conn.commit()
        conn.close()
        return jsonify({'message': 'Post deleted successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== JOINED DATA ENDPOINT ====================
@app.route('/api/joined', methods=['GET'])
def get_joined_data():
    try:
        conn = get_db()
        cursor = conn.cursor()
        query = """
        SELECT u.id, u.name, p.age, p.city, po.text, po.likes
        FROM users u
        LEFT JOIN profiles p ON u.id = p.user_id
        LEFT JOIN posts po ON u.id = po.user_id
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        conn.close()
        return jsonify([{
            'user_id': r[0],
            'name': r[1],
            'age': r[2],
            'city': r[3],
            'post_text': r[4],
            'likes': r[5]
        } for r in rows])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)