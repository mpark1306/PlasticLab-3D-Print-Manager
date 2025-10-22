"""
PlasticLab Database Manager

This handles all the database stuff - storing your print projects,
tracking what you've printed, and keeping everything organized.
"""
import sqlite3
import os
from datetime import datetime
from typing import List, Optional, Tuple
from pathlib import Path


class Database:
    """Manages your 3D print project database - basically your digital filing cabinet!"""
    
    def __init__(self, db_path: str = None):
        """
        Set up the database connection.
        
        If you don't specify a path, we'll create it in your home directory
        at ~/.plasticlab/plasticlab.db (nice and tidy!)
        """
        if db_path is None:
            # Store everything in the user's home folder so it's safe and accessible
            data_dir = Path.home() / ".plasticlab"
            data_dir.mkdir(exist_ok=True)
            self.db_path = str(data_dir / "plasticlab.db")
        else:
            self.db_path = db_path
        
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """Open up the database and get ready to work with it."""
        self.conn = sqlite3.connect(self.db_path)
        self.conn.row_factory = sqlite3.Row  # This makes results easier to work with
        self.cursor = self.conn.cursor()
    
    def create_tables(self):
        """Set up the database tables if they don't exist yet."""
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS prints (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                purpose TEXT,
                stl_file_path TEXT,
                stl_link TEXT,
                notes TEXT,
                status TEXT DEFAULT 'To Print',
                priority TEXT DEFAULT 'Normal',
                quantity INTEGER DEFAULT 1,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL,
                completed_at TEXT
            )
        """)
        self.conn.commit()
    
    def add_print(self, name: str, purpose: str = "", stl_file_path: str = "",
                  stl_link: str = "", notes: str = "", status: str = "To Print",
                  priority: str = "Normal", quantity: int = 1) -> int:
        """
        Add a new print project to your collection.
        
        Just give it a name and fill in whatever details you want - the more info
        you add, the easier it'll be to find and print later!
        
        Returns the ID of your new project.
        """
        now = datetime.now().isoformat()
        self.cursor.execute("""
            INSERT INTO prints (name, purpose, stl_file_path, stl_link, notes,
                              status, priority, quantity, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (name, purpose, stl_file_path, stl_link, notes, status, priority,
              quantity, now, now))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_all_prints(self, status_filter: Optional[str] = None) -> List[sqlite3.Row]:
        """
        Get all your print projects, optionally filtered by status.
        
        Want to see just what's left to print? Pass "To Print" as the filter.
        No filter? You'll get everything!
        """
        if status_filter and status_filter != "All":
            self.cursor.execute("""
                SELECT * FROM prints WHERE status = ? ORDER BY 
                CASE priority
                    WHEN 'High' THEN 1
                    WHEN 'Normal' THEN 2
                    WHEN 'Low' THEN 3
                END,
                created_at DESC
            """, (status_filter,))
        else:
            self.cursor.execute("""
                SELECT * FROM prints ORDER BY 
                CASE priority
                    WHEN 'High' THEN 1
                    WHEN 'Normal' THEN 2
                    WHEN 'Low' THEN 3
                END,
                created_at DESC
            """)
        return self.cursor.fetchall()
    
    def get_print_by_id(self, print_id: int) -> Optional[sqlite3.Row]:
        """Look up a specific print project by its ID."""
        self.cursor.execute("SELECT * FROM prints WHERE id = ?", (print_id,))
        return self.cursor.fetchone()
    
    def update_print(self, print_id: int, name: str = None, purpose: str = None,
                    stl_file_path: str = None, stl_link: str = None,
                    notes: str = None, status: str = None, priority: str = None,
                    quantity: int = None):
        """
        Update an existing print project.
        
        Just pass in the project ID and whatever fields you want to change.
        Leave the rest as None and they'll stay the same.
        """
        # Build the update query dynamically - only update what's been changed
        updates = []
        values = []
        
        if name is not None:
            updates.append("name = ?")
            values.append(name)
        if purpose is not None:
            updates.append("purpose = ?")
            values.append(purpose)
        if stl_file_path is not None:
            updates.append("stl_file_path = ?")
            values.append(stl_file_path)
        if stl_link is not None:
            updates.append("stl_link = ?")
            values.append(stl_link)
        if notes is not None:
            updates.append("notes = ?")
            values.append(notes)
        if status is not None:
            updates.append("status = ?")
            values.append(status)
            # Mark the completion time when you finish a print - nice for tracking!
            if status == "Completed":
                updates.append("completed_at = ?")
                values.append(datetime.now().isoformat())
        if priority is not None:
            updates.append("priority = ?")
            values.append(priority)
        if quantity is not None:
            updates.append("quantity = ?")
            values.append(quantity)
        
        if updates:
            updates.append("updated_at = ?")
            values.append(datetime.now().isoformat())
            values.append(print_id)
            
            query = f"UPDATE prints SET {', '.join(updates)} WHERE id = ?"
            self.cursor.execute(query, values)
            self.conn.commit()
    
    def delete_print(self, print_id: int):
        """Delete a print project from the database.
        
        Args:
            print_id: The ID of the print project to delete
        """
        self.cursor.execute("DELETE FROM prints WHERE id = ?", (print_id,))
        self.conn.commit()
    
    def get_statistics(self) -> dict:
        """Get some fun stats about your printing projects!"""
        stats = {}
        
        # How many total projects do we have?
        self.cursor.execute("SELECT COUNT(*) as count FROM prints")
        stats['total'] = self.cursor.fetchone()['count']
        
        # Break it down by status
        self.cursor.execute("""
            SELECT status, COUNT(*) as count FROM prints GROUP BY status
        """)
        stats['by_status'] = {row['status']: row['count'] 
                              for row in self.cursor.fetchall()}
        
        # And by priority
        self.cursor.execute("""
            SELECT priority, COUNT(*) as count FROM prints GROUP BY priority
        """)
        stats['by_priority'] = {row['priority']: row['count'] 
                                for row in self.cursor.fetchall()}
        
        return stats
    
    def close(self):
        """Clean up and close the database connection."""
        if self.conn:
            self.conn.close()
