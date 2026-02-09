#!/usr/bin/env python3
"""
Debug script to test the database connection and Task model
"""
import sys
import os
from pathlib import Path

# Add the project root to the Python path
project_root = Path().cwd()
sys.path.insert(0, str(project_root))

from backend.src.database import engine
from backend.src.models.task import Task
from sqlmodel import select
from sqlalchemy.exc import ProgrammingError

def test_database_connection():
    print("Testing database connection...")
    try:
        # Test basic connection
        with engine.connect() as conn:
            result = conn.execute(select(1))
            print("[OK] Basic database connection works")
    except Exception as e:
        print(f"[ERROR] Database connection failed: {e}")
        return False
    
    return True

def test_task_model():
    print("\nTesting Task model...")
    try:
        # Check if Task table exists and has the expected columns
        from sqlalchemy import inspect
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        if 'tasks' not in tables:
            print("[ERROR] 'tasks' table does not exist")
            return False
        
        print("[OK] 'tasks' table exists")
        
        # Get column info
        columns = inspector.get_columns('tasks')
        column_names = [col['name'] for col in columns]
        
        expected_columns = ['id', 'title', 'description', 'status', 'priority', 'tags', 'due_at', 'remind_at', 'user_id', 'is_recurring', 'recurrence_pattern', 'created_at', 'updated_at', 'completed_at']
        
        missing_columns = [col for col in expected_columns if col not in column_names]
        if missing_columns:
            print(f"[ERROR] Missing columns in 'tasks' table: {missing_columns}")
            print(f"   Available columns: {column_names}")
            return False
        
        print("[OK] All expected columns exist in 'tasks' table")
        return True
        
    except Exception as e:
        print(f"[ERROR] Error checking Task model/table: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_session_creation():
    print("\nTesting session creation...")
    try:
        from backend.src.database import get_session
        from sqlmodel import Session
        
        # Create a session manually
        with Session(engine) as session:
            print("[OK] Session creation works")
            
            # Try to query tasks for a user (should return empty list)
            try:
                statement = select(Task).where(Task.user_id == "nonexistent_user")
                tasks = session.exec(statement).all()
                print(f"[OK] Querying tasks works, got {len(tasks)} results")
            except Exception as e:
                print(f"[ERROR] Querying tasks failed: {e}")
                return False
                
        return True
    except Exception as e:
        print(f"[ERROR] Session creation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    print("=== Database and Task Model Debugging ===")
    
    success = True
    success &= test_database_connection()
    success &= test_task_model()
    success &= test_session_creation()
    
    if success:
        print("\n[OK] All tests passed!")
    else:
        print("\n[ERROR] Some tests failed!")
    
    return success

if __name__ == "__main__":
    main()