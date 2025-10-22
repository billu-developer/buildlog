"""
ULTIMATE HACKATHON WINNER - Full Stack App
Flask + AI + Real-time + Everything!
"""
from flask import Flask, render_template, jsonify, request, session
from flask_socketio import SocketIO, emit
from flask_cors import CORS
import sqlite3
import json
from datetime import datetime, timedelta
import random
import hashlib
import jwt
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = 'hackathon-winner-2025'
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# Database setup
def init_db():
    conn = sqlite3.connect('ultimate_app.db')
    c = conn.cursor()
    
    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        avatar TEXT,
        points INTEGER DEFAULT 0,
        level INTEGER DEFAULT 1,
        created_at TEXT
    )''')
    
    # Projects table
    c.execute('''CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        title TEXT NOT NULL,
        description TEXT,
        category TEXT,
        status TEXT DEFAULT 'active',
        progress INTEGER DEFAULT 0,
        priority TEXT DEFAULT 'medium',
        tags TEXT,
        created_at TEXT,
        updated_at TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')
    
    # Tasks table
    c.execute('''CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER,
        title TEXT NOT NULL,
        completed INTEGER DEFAULT 0,
        due_date TEXT,
        created_at TEXT,
        FOREIGN KEY(project_id) REFERENCES projects(id)
    )''')
    
    # Activity log
    c.execute('''CREATE TABLE IF NOT EXISTS activity (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        action TEXT,
        details TEXT,
        timestamp TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')
    
    # Achievements
    c.execute('''CREATE TABLE IF NOT EXISTS achievements (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        achievement_type TEXT,
        unlocked_at TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')
    
    # Leaderboard
    c.execute('''CREATE TABLE IF NOT EXISTS leaderboard (
        user_id INTEGER PRIMARY KEY,
        total_projects INTEGER DEFAULT 0,
        total_tasks INTEGER DEFAULT 0,
        streak_days INTEGER DEFAULT 0,
        last_active TEXT,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )''')
    
    conn.commit()
    conn.close()

init_db()

# AI-Powered Insights
def generate_ai_insights(user_id):
    conn = sqlite3.connect('ultimate_app.db')
    c = conn.cursor()
    
    # Get user data
    c.execute('SELECT * FROM projects WHERE user_id = ?', (user_id,))
    projects = c.fetchall()
    
    c.execute('SELECT * FROM activity WHERE user_id = ? ORDER BY timestamp DESC LIMIT 50', (user_id,))
    activities = c.fetchall()
    
    conn.close()
    
    insights = []
    
    # Productivity analysis
    if len(activities) > 10:
        recent_days = {}
        for activity in activities[:30]:
            day = activity[4].split('T')[0]
            recent_days[day] = recent_days.get(day, 0) + 1
        
        if recent_days:
            most_productive = max(recent_days.items(), key=lambda x: x[1])
            insights.append({
                'type': 'productivity',
                'title': 'Peak Productivity',
                'message': f'You were most active on {most_productive[0]} with {most_productive[1]} actions!',
                'icon': '📊'
            })
    
    # Project completion rate
    if len(projects) > 0:
        completed = sum(1 for p in projects if p[4] == 'completed')
        rate = (completed / len(projects)) * 100
        
        if rate > 70:
            insights.append({
                'type': 'success',
                'title': 'High Achiever',
                'message': f'{rate:.0f}% completion rate! You\'re crushing it! 🏆',
                'icon': '🎯'
            })
        elif rate < 30:
            insights.append({
                'type': 'motivation',
                'title': 'Focus Time',
                'message': 'Try focusing on completing existing projects before starting new ones!',
                'icon': '💡'
            })
    
    # Streak detection
    if len(activities) > 0:
        dates = sorted(set(a[4].split('T')[0] for a in activities))
        streak = 1
        for i in range(len(dates) - 1, 0, -1):
            d1 = datetime.fromisoformat(dates[i])
            d2 = datetime.fromisoformat(dates[i-1])
            if (d1 - d2).days == 1:
                streak += 1
            else:
                break
        
        if streak >= 7:
            insights.append({
                'type': 'streak',
                'title': f'{streak} Day Streak! 🔥',
                'message': 'You\'re on fire! Keep the momentum going!',
                'icon': '🔥'
            })
    
    # Smart recommendations
    insights.append({
        'type': 'recommendation',
        'title': 'AI Recommendation',
        'message': random.choice([
            'Break large projects into smaller tasks for better progress tracking!',
            'Set specific deadlines to boost completion rates!',
            'Review your completed projects to identify patterns!',
            'Take breaks between intense work sessions for better productivity!'
        ]),
        'icon': '🤖'
    })
    
    return insights

# Routes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    email = data.get('email')
    password = hashlib.sha256(data.get('password').encode()).hexdigest()
    
    conn = sqlite3.connect('ultimate_app.db')
    c = conn.cursor()
    
    try:
        c.execute('INSERT INTO users (username, email, password, created_at) VALUES (?, ?, ?, ?)',
                  (username, email, password, datetime.now().isoformat()))
        user_id = c.lastrowid
        
        # Initialize leaderboard entry
        c.execute('INSERT INTO leaderboard (user_id, last_active) VALUES (?, ?)',
                  (user_id, datetime.now().isoformat()))
        
        conn.commit()
        
        token = jwt.encode({'user_id': user_id}, app.config['SECRET_KEY'], algorithm='HS256')
        
        return jsonify({'success': True, 'token': token, 'user_id': user_id})
    except sqlite3.IntegrityError:
        return jsonify({'success': False, 'error': 'User already exists'}), 400
    finally:
        conn.close()

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    email = data.get('email')
    password = hashlib.sha256(data.get('password').encode()).hexdigest()
    
    conn = sqlite3.connect('ultimate_app.db')
    c = conn.cursor()
    c.execute('SELECT id, username FROM users WHERE email = ? AND password = ?', (email, password))
    user = c.fetchone()
    conn.close()
    
    if user:
        token = jwt.encode({'user_id': user[0]}, app.config['SECRET_KEY'], algorithm='HS256')
        return jsonify({'success': True, 'token': token, 'user_id': user[0], 'username': user[1]})
    
    return jsonify({'success': False, 'error': 'Invalid credentials'}), 401

@app.route('/api/projects', methods=['GET', 'POST'])
def projects():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
        user_id = payload['user_id']
    except:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = sqlite3.connect('ultimate_app.db')
    c = conn.cursor()
    
    if request.method == 'POST':
        data = request.json
        c.execute('''INSERT INTO projects 
                     (user_id, title, description, category, priority, tags, created_at, updated_at)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                  (user_id, data['title'], data.get('description', ''), 
                   data.get('category', 'general'), data.get('priority', 'medium'),
                   json.dumps(data.get('tags', [])), datetime.now().isoformat(), 
                   datetime.now().isoformat()))
        
        project_id = c.lastrowid
        
        # Log activity
        c.execute('INSERT INTO activity (user_id, action, details, timestamp) VALUES (?, ?, ?, ?)',
                  (user_id, 'created_project', data['title'], datetime.now().isoformat()))
        
        # Update leaderboard
        c.execute('UPDATE leaderboard SET total_projects = total_projects + 1 WHERE user_id = ?', (user_id,))
        
        conn.commit()
        
        # Broadcast to all connected clients
        socketio.emit('new_project', {'user_id': user_id, 'project': data['title']})
        
        conn.close()
        return jsonify({'success': True, 'project_id': project_id})
    
    else:
        c.execute('SELECT * FROM projects WHERE user_id = ? ORDER BY updated_at DESC', (user_id,))
        projects = []
        for row in c.fetchall():
            projects.append({
                'id': row[0],
                'title': row[2],
                'description': row[3],
                'category': row[4],
                'status': row[5],
                'progress': row[6],
                'priority': row[7],
                'tags': json.loads(row[8]) if row[8] else [],
                'created_at': row[9],
                'updated_at': row[10]
            })
        
        conn.close()
        return jsonify(projects)

@app.route('/api/insights', methods=['GET'])
def insights():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
        user_id = payload['user_id']
    except:
        return jsonify({'error': 'Unauthorized'}), 401
    
    insights = generate_ai_insights(user_id)
    return jsonify(insights)

@app.route('/api/leaderboard', methods=['GET'])
def leaderboard():
    conn = sqlite3.connect('ultimate_app.db')
    c = conn.cursor()
    
    c.execute('''SELECT u.username, u.points, u.level, l.total_projects, l.total_tasks, l.streak_days
                 FROM users u
                 JOIN leaderboard l ON u.id = l.user_id
                 ORDER BY u.points DESC
                 LIMIT 10''')
    
    leaders = []
    for row in c.fetchall():
        leaders.append({
            'username': row[0],
            'points': row[1],
            'level': row[2],
            'projects': row[3],
            'tasks': row[4],
            'streak': row[5]
        })
    
    conn.close()
    return jsonify(leaders)

@app.route('/api/stats', methods=['GET'])
def stats():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    
    try:
        payload = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
        user_id = payload['user_id']
    except:
        return jsonify({'error': 'Unauthorized'}), 401
    
    conn = sqlite3.connect('ultimate_app.db')
    c = conn.cursor()
    
    # Get comprehensive stats
    c.execute('SELECT COUNT(*) FROM projects WHERE user_id = ?', (user_id,))
    total_projects = c.fetchone()[0]
    
    c.execute('SELECT COUNT(*) FROM projects WHERE user_id = ? AND status = "completed"', (user_id,))
    completed_projects = c.fetchone()[0]
    
    c.execute('SELECT COUNT(*) FROM tasks WHERE project_id IN (SELECT id FROM projects WHERE user_id = ?)', (user_id,))
    total_tasks = c.fetchone()[0]
    
    c.execute('SELECT points, level FROM users WHERE id = ?', (user_id,))
    user_data = c.fetchone()
    
    c.execute('SELECT streak_days FROM leaderboard WHERE user_id = ?', (user_id,))
    streak = c.fetchone()[0]
    
    conn.close()
    
    return jsonify({
        'total_projects': total_projects,
        'completed_projects': completed_projects,
        'total_tasks': total_tasks,
        'points': user_data[0],
        'level': user_data[1],
        'streak': streak,
        'completion_rate': (completed_projects / total_projects * 100) if total_projects > 0 else 0
    })

# WebSocket events for real-time features
@socketio.on('connect')
def handle_connect():
    print('Client connected')
    emit('connected', {'message': 'Connected to server!'})

@socketio.on('update_progress')
def handle_progress(data):
    emit('progress_update', data, broadcast=True)

@socketio.on('achievement_unlocked')
def handle_achievement(data):
    emit('new_achievement', data, broadcast=True)

if __name__ == '__main__':
    socketio.run(app, debug=True, host='0.0.0.0', port=5000)
