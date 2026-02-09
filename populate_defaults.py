"""
Script to populate default values for newly added columns in the tasks table
"""
import sys
import os
from pathlib import Path

# Add the project root to the Python path
project_root = Path().cwd()
sys.path.insert(0, str(project_root))

from backend.src.database import engine
from sqlalchemy import text

def populate_default_values():
    """Populate default values for newly added columns"""
    print("Populating default values for newly added columns...")
    
    with engine.connect() as conn:
        # Update records to have default values for new columns
        # Set default status for existing tasks
        conn.execute(text("""
            UPDATE tasks 
            SET status = COALESCE(status, 'pending'),
                priority = COALESCE(priority, 'medium'),
                is_recurring = COALESCE(is_recurring, false),
                completed_at = CASE WHEN completed = true THEN COALESCE(completed_at, CURRENT_TIMESTAMP) ELSE NULL END
            WHERE TRUE;
        """))
        
        # Commit the changes
        conn.commit()
        
        print("Default values populated successfully.")

if __name__ == "__main__":
    print("=== Populating Default Values ===")
    populate_default_values()
    print("=== Default Values Populated ===")