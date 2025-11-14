# app.py
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Function to initialize the database
def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS signups (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_name TEXT NOT NULL,
            volunteer_email TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Route for the home page to display signups
@app.route('/')
def index():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    # Fetch all signups, ordered by the most recent
    cursor.execute('SELECT id, event_name, volunteer_email FROM signups ORDER BY id DESC')
    signups = cursor.fetchall()
    conn.close()
    return render_template('index.html', signups=signups)

# Route to display the form page
@app.route('/add')
def add():
    return render_template('add.html')

# Route to handle form submission
@app.route('/submit', methods=['POST'])
def submit():
    event_name = request.form['event_name']
    volunteer_email = request.form['volunteer_email']
    
    if event_name and volunteer_email:
        conn = sqlite3.connect('database.db')
        cursor = conn.cursor()
        cursor.execute('INSERT INTO signups (event_name, volunteer_email) VALUES (?, ?)', (event_name, volunteer_email))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    else:
        # Handle cases where form data might be missing
        return "Both fields are required!", 400

if __name__ == '__main__':
    init_db()  # Ensure the database and table are created on startup
    app.run(debug=True)