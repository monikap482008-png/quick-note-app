from flask import Flask, render_template, request, jsonify
import sqlite3
app = Flask(__name__)
def init_db():
    conn = sqlite3.connect('notes.db')
    conn.execute('CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, text TEXT)')
    conn.close()
@app.route('/')
def index():
    conn = sqlite3.connect('notes.db')
    notes = conn.execute('SELECT * FROM notes ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', notes=notes)
@app.route('/save', methods=['POST'])
def save():
    text = request.json['text']
    conn = sqlite3.connect('notes.db')
    conn.execute('INSERT INTO notes (text) VALUES (?)', (text,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'saved'})
if __name__ == '__main__':
    init_db()
    app.run(debug=True)
