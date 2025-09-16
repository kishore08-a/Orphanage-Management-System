from flask import Flask, request, jsonify
import sqlite3
from flask_cors import CORS
import traceback  # For detailed error tracking

app = Flask(__name__)
CORS(app)  # Enables CORS for all routes

# Database Setup
def init_db():
    with sqlite3.connect('orphanage.db') as conn:
        cursor = conn.cursor()

        cursor.execute('''CREATE TABLE IF NOT EXISTS orphans (
            id INTEGER PRIMARY KEY,
            name TEXT,
            age INTEGER,
            guardian TEXT
        )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS staff (
            id INTEGER PRIMARY KEY,
            name TEXT,
            role TEXT
        )''')

        cursor.execute('''CREATE TABLE IF NOT EXISTS donations (
            id INTEGER PRIMARY KEY,
            donor TEXT,
            name TEXT,
            amount REAL
        )''')

init_db()

# Utility Function to Add Records
def add_record(table, data):
    with sqlite3.connect('orphanage.db') as conn:
        cursor = conn.cursor()
        keys = ', '.join(data.keys())
        values = ', '.join(['?'] * len(data))
        cursor.execute(f'INSERT INTO {table} ({keys}) VALUES ({values})', tuple(data.values()))

# Utility Function to Delete Records
def delete_record(table, record_id):
    with sqlite3.connect('orphanage.db') as conn:
        cursor = conn.cursor()
        cursor.execute(f'DELETE FROM {table} WHERE id = ?', (record_id,))

# Routes
@app.route('/add_orphan', methods=['POST'])
def add_orphan():
    try:
        data = request.form
        add_record('orphans', data)
        return jsonify({"message": "Orphan added successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/add_staff', methods=['POST'])
def add_staff():
    try:
        data = request.form
        add_record('staff', data)
        return jsonify({"message": "Staff added successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/add_donation', methods=['POST'])
def add_donation():
    try:
        data = request.form
        add_record('donations', data)
        return jsonify({"message": "Donation added successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/delete_orphan/<int:id>', methods=['DELETE'])
def delete_orphan(id):
    try:
        delete_record('orphans', id)
        return jsonify({"message": "Orphan deleted successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/delete_staff/<int:id>', methods=['DELETE'])
def delete_staff(id):
    try:
        delete_record('staff', id)
        return jsonify({"message": "Staff deleted successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/delete_donation/<int:id>', methods=['DELETE'])
def delete_donation(id):
    try:
        delete_record('donations', id)
        return jsonify({"message": "Donation deleted successfully!"})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/view_orphans', methods=['GET'])
def view_orphans():
    with sqlite3.connect('orphanage.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM orphans')
        return jsonify(cursor.fetchall())

@app.route('/view_staff', methods=['GET'])
def view_staff():
    with sqlite3.connect('orphanage.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM staff')
        return jsonify(cursor.fetchall())

@app.route('/view_donations', methods=['GET'])
def view_donations():
    with sqlite3.connect('orphanage.db') as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM donations')
        return jsonify(cursor.fetchall())

if __name__ == "__main__":
    app.run(debug=True)
