from flask import Flask, jsonify, request, render_template, g
import sqlite3
from pathlib import Path


def create_app(database=None):
    app = Flask(__name__)
    app.config['DATABASE'] = str(database or Path(__file__).with_name('tasks.db'))

    def db():
        if 'db' not in g:
            g.db = sqlite3.connect(app.config['DATABASE'])
            g.db.row_factory = sqlite3.Row
            g.db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL, priority TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)")
            g.db.commit()
        return g.db

    @app.teardown_appcontext
    def close_db(error):
        conn = g.pop('db', None)
        if conn is not None:
            conn.close()

    @app.get('/')
    def home():
        return render_template('index.html')

    @app.get('/api/tasks')
    def list_tasks():
        return jsonify([dict(row) for row in db().execute('SELECT * FROM tasks ORDER BY id DESC')])

    @app.post('/api/tasks')
    def add_task():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error='Expected a JSON object'), 400
        title, priority = data.get('title'), data.get('priority', 'Medium')
        if not isinstance(title, str) or not 1 <= len(title.strip()) <= 120 or priority not in ('Low', 'Medium', 'High'):
            return jsonify(error='Enter a title (1–120 characters) and valid priority'), 400
        conn = db()
        cursor = conn.execute('INSERT INTO tasks(title, priority) VALUES (?, ?)', (title.strip(), priority))
        conn.commit()
        return jsonify(dict(conn.execute('SELECT * FROM tasks WHERE id=?', (cursor.lastrowid,)).fetchone())), 201

    @app.patch('/api/tasks/<int:task_id>')
    def update_task(task_id):
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or type(data.get('done')) is not bool:
            return jsonify(error='done must be a boolean'), 400
        conn = db()
        cursor = conn.execute('UPDATE tasks SET done=? WHERE id=?', (int(data['done']), task_id))
        conn.commit()
        if not cursor.rowcount:
            return jsonify(error='Task not found'), 404
        return jsonify(dict(conn.execute('SELECT * FROM tasks WHERE id=?', (task_id,)).fetchone()))

    @app.delete('/api/tasks/<int:task_id>')
    def delete_task(task_id):
        conn = db()
        cursor = conn.execute('DELETE FROM tasks WHERE id=?', (task_id,))
        conn.commit()
        if not cursor.rowcount:
            return jsonify(error='Task not found'), 404
        return '', 204

    return app


if __name__ == '__main__':
    create_app().run()
