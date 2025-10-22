"""
Database management for BuildLog using SQLite.
"""
import sqlite3
import os
from datetime import datetime
from typing import List, Dict, Optional, Tuple


class DatabaseManager:
    """Manages SQLite database operations for BuildLog."""
    
    def __init__(self, db_path: str = "buildlog.db"):
        """Initialize database manager."""
        self.db_path = db_path
        self.conn = None

    def initialize(self):
        """Initialize database connection and create tables."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row
        self._create_tables()

    def _create_tables(self):
        """Create database tables if they don't exist."""
        cursor = self.conn.cursor()
        
        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at INTEGER NOT NULL
            )
        """)
        
        # Check if projects table exists and needs migration
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='projects'")
        table_exists = cursor.fetchone()
        
        if table_exists:
            # Check if user_id column exists
            cursor.execute("PRAGMA table_info(projects)")
            columns = [col[1] for col in cursor.fetchall()]
            
            if 'user_id' not in columns:
                # Migrate old table: add user_id column with default value
                cursor.execute("ALTER TABLE projects ADD COLUMN user_id INTEGER DEFAULT 1")
                self.conn.commit()
        
        # Projects table (now with user_id)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER DEFAULT 1,
                title TEXT NOT NULL,
                created_at INTEGER NOT NULL,
                updated_at INTEGER NOT NULL
            )
        """)
        
        # Entries table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS entries (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                what_went_wrong TEXT,
                what_was_learned TEXT,
                next_steps TEXT,
                created_at INTEGER NOT NULL,
                updated_at INTEGER NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
            )
        """)
        
        # Settings table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)
        
        # Create indexes
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_projects_updated 
            ON projects(updated_at DESC)
        """)
        
        cursor.execute("""
            CREATE INDEX IF NOT EXISTS idx_entries_project 
            ON entries(project_id, created_at DESC)
        """)
        
        self.conn.commit()

    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()

    # User operations
    def create_user(self, username: str, email: str, password: str) -> int:
        """Create a new user."""
        import hashlib
        cursor = self.conn.cursor()
        now = int(datetime.now().timestamp())
        
        # Hash password
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        try:
            cursor.execute(
                "INSERT INTO users (username, email, password, created_at) VALUES (?, ?, ?, ?)",
                (username, email, hashed_password, now)
            )
            self.conn.commit()
            return cursor.lastrowid
        except sqlite3.IntegrityError:
            raise ValueError("Username or email already exists")

    def login_user(self, email: str, password: str) -> Optional[Dict]:
        """Login user and return user data."""
        import hashlib
        cursor = self.conn.cursor()
        
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        cursor.execute(
            "SELECT * FROM users WHERE email = ? AND password = ?",
            (email, hashed_password)
        )
        row = cursor.fetchone()
        return dict(row) if row else None

    def get_user(self, user_id: int) -> Optional[Dict]:
        """Get user by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

    # Project operations
    def create_project(self, title: str, user_id: int = 1) -> int:
        """Create a new project."""
        cursor = self.conn.cursor()
        now = int(datetime.now().timestamp())
        cursor.execute(
            "INSERT INTO projects (user_id, title, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (user_id, title, now, now)
        )
        self.conn.commit()
        return cursor.lastrowid

    def get_project(self, project_id: int) -> Optional[Dict]:
        """Get a project by ID."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT p.*, COUNT(e.id) as entry_count
            FROM projects p
            LEFT JOIN entries e ON p.id = e.project_id
            WHERE p.id = ?
            GROUP BY p.id
        """, (project_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

    def get_all_projects(self) -> List[Dict]:
        """Get all projects."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT p.*, COUNT(e.id) as entry_count
            FROM projects p
            LEFT JOIN entries e ON p.id = e.project_id
            GROUP BY p.id
            ORDER BY p.updated_at DESC
        """)
        return [dict(row) for row in cursor.fetchall()]

    def update_project(self, project_id: int, title: str):
        """Update project title."""
        cursor = self.conn.cursor()
        now = int(datetime.now().timestamp())
        cursor.execute(
            "UPDATE projects SET title = ?, updated_at = ? WHERE id = ?",
            (title, now, project_id)
        )
        self.conn.commit()

    def delete_project(self, project_id: int):
        """Delete a project and all its entries."""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM projects WHERE id = ?", (project_id,))
        self.conn.commit()

    def search_projects(self, query: str) -> List[Dict]:
        """Search projects by title."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT p.*, COUNT(e.id) as entry_count
            FROM projects p
            LEFT JOIN entries e ON p.id = e.project_id
            WHERE p.title LIKE ?
            GROUP BY p.id
            ORDER BY p.updated_at DESC
        """, (f"%{query}%",))
        return [dict(row) for row in cursor.fetchall()]

    # Entry operations
    def create_entry(self, project_id: int, what_went_wrong: str, 
                    what_was_learned: str, next_steps: str) -> int:
        """Create a new entry."""
        # Validate at least one field is filled
        if not any([what_went_wrong.strip(), what_was_learned.strip(), next_steps.strip()]):
            raise ValueError("At least one field must be filled")
        
        cursor = self.conn.cursor()
        now = int(datetime.now().timestamp())
        cursor.execute("""
            INSERT INTO entries 
            (project_id, what_went_wrong, what_was_learned, next_steps, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (project_id, what_went_wrong, what_was_learned, next_steps, now, now))
        
        # Update project timestamp
        cursor.execute(
            "UPDATE projects SET updated_at = ? WHERE id = ?",
            (now, project_id)
        )
        
        self.conn.commit()
        return cursor.lastrowid

    def get_entry(self, entry_id: int) -> Optional[Dict]:
        """Get an entry by ID."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM entries WHERE id = ?", (entry_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

    def get_entries_by_project(self, project_id: int) -> List[Dict]:
        """Get all entries for a project."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM entries 
            WHERE project_id = ? 
            ORDER BY created_at DESC
        """, (project_id,))
        return [dict(row) for row in cursor.fetchall()]

    def update_entry(self, entry_id: int, what_went_wrong: str,
                    what_was_learned: str, next_steps: str):
        """Update an entry."""
        # Validate at least one field is filled
        if not any([what_went_wrong.strip(), what_was_learned.strip(), next_steps.strip()]):
            raise ValueError("At least one field must be filled")
        
        cursor = self.conn.cursor()
        now = int(datetime.now().timestamp())
        
        # Get project_id first
        cursor.execute("SELECT project_id FROM entries WHERE id = ?", (entry_id,))
        row = cursor.fetchone()
        if not row:
            raise ValueError("Entry not found")
        project_id = row[0]
        
        cursor.execute("""
            UPDATE entries 
            SET what_went_wrong = ?, what_was_learned = ?, next_steps = ?, updated_at = ?
            WHERE id = ?
        """, (what_went_wrong, what_was_learned, next_steps, now, entry_id))
        
        # Update project timestamp
        cursor.execute(
            "UPDATE projects SET updated_at = ? WHERE id = ?",
            (now, project_id)
        )
        
        self.conn.commit()

    def delete_entry(self, entry_id: int):
        """Delete an entry."""
        cursor = self.conn.cursor()
        
        # Get project_id first
        cursor.execute("SELECT project_id FROM entries WHERE id = ?", (entry_id,))
        row = cursor.fetchone()
        if row:
            project_id = row[0]
            cursor.execute("DELETE FROM entries WHERE id = ?", (entry_id,))
            
            # Update project timestamp
            now = int(datetime.now().timestamp())
            cursor.execute(
                "UPDATE projects SET updated_at = ? WHERE id = ?",
                (now, project_id)
            )
            
            self.conn.commit()

    def search_entries(self, query: str) -> List[Dict]:
        """Search entries by content."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT * FROM entries
            WHERE what_went_wrong LIKE ? 
               OR what_was_learned LIKE ? 
               OR next_steps LIKE ?
            ORDER BY created_at DESC
        """, (f"%{query}%", f"%{query}%", f"%{query}%"))
        return [dict(row) for row in cursor.fetchall()]

    # Analytics operations
    def get_overall_stats(self) -> Dict:
        """Get overall statistics."""
        cursor = self.conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM projects")
        total_projects = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM entries")
        total_entries = cursor.fetchone()[0]
        
        # Active projects (with entries in last 30 days)
        thirty_days_ago = int(datetime.now().timestamp()) - (30 * 24 * 60 * 60)
        cursor.execute("""
            SELECT COUNT(DISTINCT project_id) 
            FROM entries 
            WHERE created_at > ?
        """, (thirty_days_ago,))
        active_projects = cursor.fetchone()[0]
        
        return {
            'total_projects': total_projects,
            'total_entries': total_entries,
            'active_projects': active_projects
        }

    def get_recent_activity(self, limit: int = 5) -> List[Dict]:
        """Get recent activity."""
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT e.*, p.title as project_title
            FROM entries e
            INNER JOIN projects p ON e.project_id = p.id
            ORDER BY e.created_at DESC
            LIMIT ?
        """, (limit,))
        return [dict(row) for row in cursor.fetchall()]

    # Settings operations
    def get_setting(self, key: str, default: str = None) -> Optional[str]:
        """Get a setting value."""
        cursor = self.conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
        row = cursor.fetchone()
        return row[0] if row else default

    def set_setting(self, key: str, value: str):
        """Set a setting value."""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT OR REPLACE INTO settings (key, value) 
            VALUES (?, ?)
        """, (key, value))
        self.conn.commit()
