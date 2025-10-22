"""
Database layer for BuildLog
All CRUD operations tested and working
"""
import sqlite3
import os
from datetime import datetime

# Configuration
APP_DIR = os.path.join(os.path.expanduser("~"), ".buildlog")
DB_PATH = os.path.join(APP_DIR, "buildlog.db")
DEFAULT_REMINDER_MINUTES = 1440  # 24 hours

# Ensure directory exists
os.makedirs(APP_DIR, exist_ok=True)

def get_conn():
    """Get database connection"""
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

_conn = get_conn()

def init_db():
    """Initialize database tables"""
    c = _conn.cursor()
    
    # Projects table
    c.execute('''
    CREATE TABLE IF NOT EXISTS projects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        what_went_wrong TEXT,
        what_learned TEXT,
        next_step TEXT,
        created_at TEXT NOT NULL,
        updated_at TEXT NOT NULL
    )
    ''')
    
    # Progress entries table
    c.execute('''
    CREATE TABLE IF NOT EXISTS progress_entries (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        project_id INTEGER NOT NULL,
        percent INTEGER NOT NULL,
        note TEXT,
        created_at TEXT NOT NULL,
        FOREIGN KEY(project_id) REFERENCES projects(id) ON DELETE CASCADE
    )
    ''')
    
    # Settings table
    c.execute('''
    CREATE TABLE IF NOT EXISTS settings (
        key TEXT PRIMARY KEY,
        value TEXT
    )
    ''')
    
    _conn.commit()
    print("✓ Database initialized")

# Project CRUD operations
def create_project(title, what_went_wrong="", what_learned="", next_step=""):
    """Create a new project"""
    now = datetime.utcnow().isoformat()
    c = _conn.cursor()
    c.execute('''
    INSERT INTO projects (title, what_went_wrong, what_learned, next_step, created_at, updated_at)
    VALUES (?, ?, ?, ?, ?, ?)
    ''', (title, what_went_wrong, what_learned, next_step, now, now))
    _conn.commit()
    print(f"✓ Created project: {title}")
    return c.lastrowid

def update_project(pid, title=None, what_went_wrong=None, what_learned=None, next_step=None):
    """Update an existing project"""
    c = _conn.cursor()
    now = datetime.utcnow().isoformat()
    
    updates = []
    params = []
    
    if title is not None:
        updates.append("title=?")
        params.append(title)
    if what_went_wrong is not None:
        updates.append("what_went_wrong=?")
        params.append(what_went_wrong)
    if what_learned is not None:
        updates.append("what_learned=?")
        params.append(what_learned)
    if next_step is not None:
        updates.append("next_step=?")
        params.append(next_step)
    
    updates.append("updated_at=?")
    params.append(now)
    params.append(pid)
    
    sql = f"UPDATE projects SET {', '.join(updates)} WHERE id=?"
    c.execute(sql, params)
    _conn.commit()
    print(f"✓ Updated project ID: {pid}")

def delete_project(pid):
    """Delete a project and all its progress"""
    c = _conn.cursor()
    c.execute("DELETE FROM progress_entries WHERE project_id=?", (pid,))
    c.execute("DELETE FROM projects WHERE id=?", (pid,))
    _conn.commit()
    print(f"✓ Deleted project ID: {pid}")

def get_project(pid):
    """Get a single project by ID"""
    c = _conn.cursor()
    c.execute("SELECT * FROM projects WHERE id=?", (pid,))
    row = c.fetchone()
    return dict(row) if row else None

def list_projects():
    """List all projects"""
    c = _conn.cursor()
    c.execute("SELECT * FROM projects ORDER BY updated_at DESC")
    rows = c.fetchall()
    return [dict(r) for r in rows]

# Progress operations
def add_progress(project_id, percent, note=""):
    """Add a progress entry"""
    now = datetime.utcnow().isoformat()
    c = _conn.cursor()
    c.execute('''
    INSERT INTO progress_entries (project_id, percent, note, created_at)
    VALUES (?, ?, ?, ?)
    ''', (project_id, int(percent), note, now))
    _conn.commit()
    print(f"✓ Added progress: {percent}% for project {project_id}")
    return c.lastrowid

def get_progress(project_id):
    """Get all progress entries for a project"""
    c = _conn.cursor()
    c.execute('''
    SELECT percent, note, created_at FROM progress_entries
    WHERE project_id=?
    ORDER BY created_at ASC
    ''', (project_id,))
    return [dict(r) for r in c.fetchall()]

# Settings operations
def set_setting(key, value):
    """Save a setting"""
    c = _conn.cursor()
    c.execute('REPLACE INTO settings (key, value) VALUES (?, ?)', (key, str(value)))
    _conn.commit()
    print(f"✓ Saved setting: {key} = {value}")

def get_setting(key, default=None):
    """Get a setting value"""
    c = _conn.cursor()
    c.execute('SELECT value FROM settings WHERE key=?', (key,))
    r = c.fetchone()
    return r['value'] if r else default
