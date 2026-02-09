"""
Script to update the database schema to match the enhanced Task model
"""
import sys
import os
from pathlib import Path

# Add the project root to the Python path
project_root = Path().cwd()
sys.path.insert(0, str(project_root))

from backend.src.database import engine
from backend.src.models.task import Task
from backend.src.models.conversation import Conversation
from backend.src.models.message import Message
from backend.src.models.user import User
from sqlmodel import SQLModel
from sqlalchemy import text

def update_task_table_schema():
    """Update the tasks table to match the enhanced model"""
    print("Updating tasks table schema...")
    
    # Connect to the database
    with engine.connect() as conn:
        # Check current columns
        result = conn.execute(text("""
            SELECT column_name, data_type 
            FROM information_schema.columns 
            WHERE table_name = 'tasks'
        """))
        current_columns = {row[0]: row[1] for row in result.fetchall()}
        
        print(f"Current columns: {list(current_columns.keys())}")
        
        # Add missing columns
        missing_columns = {
            'status': 'VARCHAR(20) DEFAULT \'pending\'',
            'priority': 'VARCHAR(10) DEFAULT \'medium\'',
            'due_at': 'TIMESTAMP NULL',
            'remind_at': 'TIMESTAMP NULL',
            'is_recurring': 'BOOLEAN DEFAULT FALSE',
            'recurrence_pattern': 'VARCHAR(20) NULL',
            'completed_at': 'TIMESTAMP NULL'
        }
        
        for col_name, col_def in missing_columns.items():
            if col_name not in current_columns:
                alter_sql = f"ALTER TABLE tasks ADD COLUMN {col_name} {col_def};"
                print(f"Adding column {col_name}: {alter_sql}")
                conn.execute(text(alter_sql))
            else:
                print(f"Column {col_name} already exists")
        
        # Update the 'tags' column to be a VARCHAR instead of whatever it currently is
        if 'tags' in current_columns:
            # Change tags column to VARCHAR to accommodate JSON strings
            conn.execute(text("ALTER TABLE tasks ALTER COLUMN tags TYPE VARCHAR;"))
        
        # Commit the changes
        conn.commit()
        
        print("Schema update completed.")

def recreate_tables():
    """Drop and recreate all tables to match the enhanced model"""
    print("Dropping and recreating tables to match enhanced model...")
    
    # Import all models to register them with SQLModel metadata
    from backend.src.models.task import Task
    from backend.src.models.conversation import Conversation
    from backend.src.models.message import Message
    from backend.src.models.user import User
    
    # Drop and recreate all tables
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    
    print("Tables recreated successfully.")

if __name__ == "__main__":
    print("=== Updating Database Schema ===")
    
    # Option 1: Update schema by adding missing columns (preserves data)
    update_task_table_schema()
    
    # Option 2: Recreate tables entirely (loses data but ensures correct schema)
    # Uncomment the next line if you want to recreate tables (will lose all data)
    # recreate_tables()
    
    print("=== Schema Update Complete ===")