import os
from flask import Flask, jsonify
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

def get_db_connection():
    try:
        connection = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'db'),
            database=os.environ.get('DB_NAME', 'app_db'),
            user=os.environ.get('DB_USER', 'user'),
            password=os.environ.get('DB_PASSWORD', 'password')
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Error while connecting to MySQL: {e}")
        return None

@app.route('/')
def index():
    conn = get_db_connection()
    if conn:
        conn.close()
        # Modified for pipeline testing and portfolio branding
        return jsonify({
            "status": "success", 
            "message": "Solaflix Database Online: Power Now, Pay Easy!"
        })
    else:
        return jsonify({"status": "error", "message": "Failed to connect to the database."}), 500
    
if __name__ == '__main__':
    # Bind to 0.0.0.0 to allow external connections within the Docker container
    app.run(host='0.0.0.0', port=5000)