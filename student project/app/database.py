import os
import sqlite3
from datetime import datetime
from typing import Any, Dict, Optional

import mysql.connector
from flask import g
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash

from app import login_manager

DB_PATH = os.getenv('DATABASE_PATH', 'student_dashboard.db')


class User(UserMixin):
    def __init__(self, row):
        self.id = row['id'] if isinstance(row, dict) else row[0]
        self.username = row['username'] if isinstance(row, dict) else row[1]
        self.email = row['email'] if isinstance(row, dict) else row[2]
        self.password_hash = row['password_hash'] if isinstance(row, dict) else row[3]
        self.role = row['role'] if isinstance(row, dict) else row[4]
        self.phone = row['phone'] if isinstance(row, dict) else row[5]
        self.skills = row['skills'] if isinstance(row, dict) else row[6]
        self.profile_picture = row['profile_picture'] if isinstance(row, dict) else row[7]

    def get_id(self):
        return str(self.id)


def get_db():
    if 'db' not in g:
        if os.getenv('MYSQL_HOST'):
            g.db = mysql.connector.connect(
                host=os.getenv('MYSQL_HOST'),
                user=os.getenv('MYSQL_USER'),
                password=os.getenv('MYSQL_PASSWORD'),
                database=os.getenv('MYSQL_DB'),
                autocommit=True,
            )
        else:
            g.db = sqlite3.connect(DB_PATH)
            g.db.row_factory = sqlite3.Row
    return g.db


def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor()
        with open('schema_mysql.sql', 'r', encoding='utf-8') as fh:
            cursor.execute(fh.read(), multi=True)
        cursor.close()
        return

    cursor = conn.cursor()
    cursor.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'Student',
            phone TEXT,
            skills TEXT,
            profile_picture TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            category TEXT,
            priority TEXT,
            start_date TEXT,
            end_date TEXT,
            status TEXT,
            faculty_guide TEXT,
            project_manager TEXT,
            team_members TEXT,
            progress INTEGER DEFAULT 0,
            archived INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            project_id INTEGER,
            assignee TEXT,
            priority TEXT,
            status TEXT,
            deadline TEXT,
            estimated_hours REAL,
            actual_hours REAL,
            progress INTEGER DEFAULT 0,
            comments TEXT,
            checklist TEXT,
            subtasks TEXT,
            history TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(project_id) REFERENCES projects(id)
        );

        CREATE TABLE IF NOT EXISTS team_members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            role TEXT,
            skills TEXT,
            attendance INTEGER DEFAULT 0,
            task_allocation TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_id INTEGER,
            author TEXT,
            content TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            message TEXT,
            type TEXT,
            is_read INTEGER DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT,
            content TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            project_completion REAL,
            task_completion REAL,
            productivity_score REAL,
            average_completion_time REAL,
            pending_work REAL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        seed_data()
    cursor.close()
    conn.commit()


def seed_data():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (username, email, password_hash, role, phone, skills, profile_picture) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (
            'admin',
            'admin@studentdashboard.dev',
            generate_password_hash('Password123!'),
            'Project Lead',
            '+1 555 0100',
            'Python, UX, Project Planning',
            'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=120&q=80',
        ),
    )
    cursor.execute(
        "INSERT INTO projects (name, description, category, priority, start_date, end_date, status, faculty_guide, project_manager, team_members, progress) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            'Smart Study Planner',
            'A full-stack project dashboard for students to organize schedules and tasks.',
            'Web App',
            'High',
            '2026-07-01',
            '2026-09-30',
            'In Progress',
            'Dr. Elena Brooks',
            'Ava Chen',
            'Ava Chen, Noah Patel, Mina Rao',
            72,
        ),
    )
    cursor.execute(
        "INSERT INTO projects (name, description, category, priority, start_date, end_date, status, faculty_guide, project_manager, team_members, progress) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            'Campus Events Portal',
            'A portal to manage clubs, events, and volunteer signups.',
            'Productivity',
            'Medium',
            '2026-06-15',
            '2026-08-20',
            'Completed',
            'Prof. Marcus Hill',
            'Noah Patel',
            'Noah Patel, Mina Rao',
            100,
        ),
    )
    cursor.execute(
        "INSERT INTO tasks (title, project_id, assignee, priority, status, deadline, estimated_hours, actual_hours, progress, comments, checklist, subtasks, history) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            'Design onboarding flow',
            1,
            'Ava Chen',
            'High',
            'In Progress',
            '2026-07-30',
            10,
            8,
            80,
            'Need stakeholder approval',
            'Wireframes, Review, Finalize',
            'Create user flow, Review components',
            'Created on 2026-07-11',
        ),
    )
    cursor.execute(
        "INSERT INTO tasks (title, project_id, assignee, priority, status, deadline, estimated_hours, actual_hours, progress, comments, checklist, subtasks, history) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (
            'Prepare sprint report',
            1,
            'Mina Rao',
            'Medium',
            'Review',
            '2026-08-05',
            6,
            4,
            65,
            'Share with faculty guide',
            'Prepare metrics, Summary',
            'Review chart data',
            'Created on 2026-07-12',
        ),
    )
    cursor.execute(
        "INSERT INTO team_members (name, email, phone, role, skills, attendance, task_allocation) VALUES (?, ?, ?, ?, ?, ?, ?)",
        ('Ava Chen', 'ava@demo.dev', '+1 555 0101', 'UI/UX Designer', 'Figma, Design Systems', 95, 'Onboarding Flow'),
    )
    cursor.execute(
        "INSERT INTO team_members (name, email, phone, role, skills, attendance, task_allocation) VALUES (?, ?, ?, ?, ?, ?, ?)",
        ('Noah Patel', 'noah@demo.dev', '+1 555 0102', 'Frontend Developer', 'React, JavaScript', 92, 'Dashboard Widgets'),
    )
    cursor.execute(
        "INSERT INTO team_members (name, email, phone, role, skills, attendance, task_allocation) VALUES (?, ?, ?, ?, ?, ?, ?)",
        ('Mina Rao', 'mina@demo.dev', '+1 555 0103', 'Backend Engineer', 'Flask, APIs', 89, 'Sprint Reporting'),
    )
    cursor.execute(
        "INSERT INTO notifications (user_id, message, type) VALUES (?, ?, ?)",
        (1, 'Deadline reminder: onboarding flow due tomorrow.', 'Deadline Reminder'),
    )
    cursor.execute(
        "INSERT INTO notifications (user_id, message, type) VALUES (?, ?, ?)",
        (1, 'Task assigned: prepare sprint report.', 'Task Assigned'),
    )
    cursor.execute(
        "INSERT INTO messages (sender, content) VALUES (?, ?)",
        ('Ava', 'The UI review is ready for feedback.'),
    )
    cursor.execute(
        "INSERT INTO reports (project_completion, task_completion, productivity_score, average_completion_time, pending_work) VALUES (?, ?, ?, ?, ?)",
        (82.0, 74.0, 88.0, 5.4, 6.0),
    )
    conn.commit()


def hash_password(password: str) -> str:
    return generate_password_hash(password)


def verify_password(password_hash: str, password: str) -> bool:
    return check_password_hash(password_hash, password)


def get_user_by_id(user_id: Optional[int]):
    if not user_id:
        return None
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM users WHERE id = %s', (user_id,))
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE id = ?', (user_id,))
    row = cursor.fetchone()
    cursor.close()
    return User(row) if row else None


def get_user_by_email(email: str):
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM users WHERE email = %s', (email,))
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users WHERE email = ?', (email,))
    row = cursor.fetchone()
    cursor.close()
    return User(row) if row else None


def create_user(username: str, email: str, password: str):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)' if not os.getenv('MYSQL_HOST') else 'INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)',
        (username, email, hash_password(password)),
    )
    conn.commit()
    cursor.close()


def update_password(email: str, password: str):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE users SET password_hash = ? WHERE email = ?' if not os.getenv('MYSQL_HOST') else 'UPDATE users SET password_hash = %s WHERE email = %s',
        (hash_password(password), email),
    )
    conn.commit()
    cursor.close()


def update_profile(user_id: int, payload: Dict[str, Any]):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE users SET username = ?, email = ?, phone = ?, skills = ?, profile_picture = ? WHERE id = ?' if not os.getenv('MYSQL_HOST') else 'UPDATE users SET username = %s, email = %s, phone = %s, skills = %s, profile_picture = %s WHERE id = %s',
        (
            payload['username'],
            payload['email'],
            payload.get('phone', ''),
            payload.get('skills', ''),
            payload.get('profile_picture', ''),
            user_id,
        ),
    )
    conn.commit()
    cursor.close()


def fetch_projects():
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM projects WHERE archived = 0 ORDER BY id DESC')
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM projects WHERE archived = 0 ORDER BY id DESC')
    rows = cursor.fetchall()
    cursor.close()
    return rows


def fetch_tasks():
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM tasks ORDER BY deadline ASC')
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tasks ORDER BY deadline ASC')
    rows = cursor.fetchall()
    cursor.close()
    return rows


def fetch_team_members():
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM team_members ORDER BY id ASC')
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM team_members ORDER BY id ASC')
    rows = cursor.fetchall()
    cursor.close()
    return rows


def fetch_notifications():
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM notifications ORDER BY id DESC LIMIT 5')
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM notifications ORDER BY id DESC LIMIT 5')
    rows = cursor.fetchall()
    cursor.close()
    return rows


def fetch_messages():
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM messages ORDER BY id DESC LIMIT 6')
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM messages ORDER BY id DESC LIMIT 6')
    rows = cursor.fetchall()
    cursor.close()
    return rows


def fetch_reports():
    conn = get_db()
    if os.getenv('MYSQL_HOST'):
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM reports ORDER BY id DESC LIMIT 1')
    else:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM reports ORDER BY id DESC LIMIT 1')
    row = cursor.fetchone()
    cursor.close()
    return row


def create_project(payload: Dict[str, Any]):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO projects (name, description, category, priority, start_date, end_date, status, faculty_guide, project_manager, team_members, progress, archived) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)' if not os.getenv('MYSQL_HOST') else 'INSERT INTO projects (name, description, category, priority, start_date, end_date, status, faculty_guide, project_manager, team_members, progress, archived) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)',
        (
            payload['name'],
            payload['description'],
            payload['category'],
            payload['priority'],
            payload['start_date'],
            payload['end_date'],
            payload['status'],
            payload['faculty_guide'],
            payload['project_manager'],
            payload['team_members'],
            payload['progress'],
            0,
        ),
    )
    conn.commit()
    cursor.close()


def update_project(project_id: int, payload: Dict[str, Any]):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'UPDATE projects SET name = ?, description = ?, category = ?, priority = ?, start_date = ?, end_date = ?, status = ?, faculty_guide = ?, project_manager = ?, team_members = ?, progress = ? WHERE id = ?' if not os.getenv('MYSQL_HOST') else 'UPDATE projects SET name = %s, description = %s, category = %s, priority = %s, start_date = %s, end_date = %s, status = %s, faculty_guide = %s, project_manager = %s, team_members = %s, progress = %s WHERE id = %s',
        (
            payload['name'],
            payload['description'],
            payload['category'],
            payload['priority'],
            payload['start_date'],
            payload['end_date'],
            payload['status'],
            payload['faculty_guide'],
            payload['project_manager'],
            payload['team_members'],
            payload['progress'],
            project_id,
        ),
    )
    conn.commit()
    cursor.close()


def archive_project(project_id: int):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE projects SET archived = 1 WHERE id = ?' if not os.getenv('MYSQL_HOST') else 'UPDATE projects SET archived = 1 WHERE id = %s', (project_id,))
    conn.commit()
    cursor.close()


def create_task(payload: Dict[str, Any]):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute(
        'INSERT INTO tasks (title, project_id, assignee, priority, status, deadline, estimated_hours, actual_hours, progress, comments, checklist, subtasks, history) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)' if not os.getenv('MYSQL_HOST') else 'INSERT INTO tasks (title, project_id, assignee, priority, status, deadline, estimated_hours, actual_hours, progress, comments, checklist, subtasks, history) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)',
        (
            payload['title'],
            payload['project_id'],
            payload['assignee'],
            payload['priority'],
            payload['status'],
            payload['deadline'],
            payload['estimated_hours'],
            payload['actual_hours'],
            payload['progress'],
            payload.get('comments', ''),
            payload.get('checklist', ''),
            payload.get('subtasks', ''),
            payload.get('history', ''),
        ),
    )
    conn.commit()
    cursor.close()


def update_task_status(task_id: int, status: str):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE tasks SET status = ? WHERE id = ?' if not os.getenv('MYSQL_HOST') else 'UPDATE tasks SET status = %s WHERE id = %s', (status, task_id))
    conn.commit()
    cursor.close()


def suggest_priority(deadline: str, status: str) -> str:
    if status in {'Completed', 'Done'}:
        return 'Low'
    if not deadline:
        return 'Medium'
    today = datetime.now().date()
    due_date = datetime.strptime(deadline, '%Y-%m-%d').date()
    delta = (due_date - today).days
    if delta <= 3:
        return 'High'
    if delta <= 7:
        return 'Medium'
    return 'Low'
