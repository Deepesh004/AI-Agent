import sqlite3
import os
from datetime import datetime
import json

class Database:
    def __init__(self, db_path):
        self.db_path = db_path
        self.init_db()

    def init_db(self):
        """Initialize the database with the reports table."""
        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS reports (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    query TEXT NOT NULL,
                    sources TEXT NOT NULL,
                    summary TEXT NOT NULL,
                    key_points TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            conn.commit()

    def save_report(self, query, sources, summary, key_points):
        """Save a research report to the database."""
        with sqlite3.connect(self.db_path) as conn:
            conn.execute('''
                INSERT INTO reports (query, sources, summary, key_points)
                VALUES (?, ?, ?, ?)
            ''', (query, json.dumps(sources), summary, json.dumps(key_points)))
            conn.commit()
            return conn.execute('SELECT last_insert_rowid()').fetchone()[0]

    def get_all_reports(self):
        """Get all reports from the database."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute('''
                SELECT id, query, sources, summary, key_points, created_at
                FROM reports
                ORDER BY created_at DESC
            ''')
            return cursor.fetchall()

    def get_report(self, report_id):
        """Get a specific report by ID."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute('''
                SELECT id, query, sources, summary, key_points, created_at
                FROM reports
                WHERE id = ?
            ''', (report_id,))
            return cursor.fetchone()

    def search_reports(self, search_term):
        """Search reports by query content."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.execute('''
                SELECT id, query, sources, summary, key_points, created_at
                FROM reports
                WHERE query LIKE ?
                ORDER BY created_at DESC
            ''', (f'%{search_term}%',))
            return cursor.fetchall()
