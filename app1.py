from flask import Flask, jsonify, request
from flask_cors import CORS
import mysql.connector

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

db_config = {
    "host": "trialdatabase1.cgxwamg24n79.us-east-1.rds.amazonaws.com",
    "user": "admin",
    "password": "Admin#1234",
    "database": "trialdb"
}

# Root endpoint (for ALB + browser)
@app.route("/")
def root():
    return "Backend is running", 200

# Health check endpoint (for ALB)
@app.route("/health")
def health():
    return "OK", 200

# Update to POST to receive the username/password
@app.route("/login", methods=['POST'])
def login():
    try:
        # 1. Get data from JS
        data = request.get_json()
        u_in = data.get('username')
        p_in = data.get('password')

        conn = mysql.connector.connect(**db_config)
        cursor = conn.cursor(dictionary=True)
        
        # 2. Check if BOTH username and password match
        # (Note: In production, never store plain text passwords!)
        query = "SELECT id, username, email FROM users WHERE username = %s AND password = %s"
        cursor.execute(query, (u_in, p_in))
        
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user:
            return jsonify({"message": "Success", "user": user}), 200
        else:
            return jsonify({"message": "Invalid username or password"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ... (main block stays the same)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
