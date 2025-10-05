from flask import Flask, request, jsonify, render_template
import mysql.connector
from config import DB_CONFIG

app = Flask(__name__)


def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def index():
    return render_template('form.html')

@app.route('/register', methods=['POST'])
def register_user():
    username = request.form.get('username')
    password = request.form.get('password')
    phone = request.form.get('phone')
    if not username or not password or not phone:
       return jsonify({"error": "Missing fields"}), 400
    conn = get_db_connection()
    cursor = conn.cursor()

    sql = "INSERT INTO users (username, password, phone) VALUES (%s, %s, %s)"
    values = (username, password, phone)

    cursor.execute(sql, values)
    conn.commit()

    cursor.close()
    conn.close()

    return jsonify({"message": "User registered successfully!"}), 201

@app.route('/submit', methods=['POST'])
def submit_form():
    username = request.form.get('username')
    password = request.form.get('password')
    phone = request.form.get('phone')

    if not username or not password or not phone:
        return jsonify({"error": "Missing fields"}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO users (username, password, phone) VALUES (%s, %s, %s)", (username, password, phone))
    conn.commit()
    cursor.close()
    conn.close()

    return render_template('submitted.html')

@app.route('/users')
def view_users():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template('users.html', users=users)

if __name__ == '__main__':
    app.run(debug=True)

