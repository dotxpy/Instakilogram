from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__, static_folder='.', static_url_path='')
CORS(app)  # Enable CORS for all routes

# File to store login attempts
LOG_FILE = 'login_attempts.json'

@app.route('/')
def serve_frontend():
    return send_from_directory('.', 'index.html')

@app.route('/login', methods=['POST'])
def login():
    try:
        # Get login data from request
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        print(f"Login attempt - Username: {username}, Password: {password}")
        
        # Log the login attempt
        log_login_attempt(username, password)
        
        # Always return success for this demo
        # In a real application, you would validate credentials here
        return jsonify({
            'success': True, 
            'message': 'Login successful'
        }), 200
        
    except Exception as e:
        print(f"Error: {e}")
        return jsonify({
            'success': False, 
            'message': 'Internal server error'
        }), 500

def log_login_attempt(username, password):
    """Log login attempts to a JSON file"""
    try:
        # Create file if it doesn't exist
        if not os.path.exists(LOG_FILE):
            with open(LOG_FILE, 'w') as f:
                json.dump([], f)
        
        # Read existing data
        with open(LOG_FILE, 'r') as f:
            attempts = json.load(f)
        
        # Add new attempt
        attempts.append({
            'username': username,
            'password': password,
            'timestamp': str(datetime.now())
        })
        
        # Write back to file
        with open(LOG_FILE, 'w') as f:
            json.dump(attempts, f, indent=2)
            
        print(f"Logged login attempt for user: {username}")
            
    except Exception as e:
        print(f"Error logging attempt: {e}")

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)