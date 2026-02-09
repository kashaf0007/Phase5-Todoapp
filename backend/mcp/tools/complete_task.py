"""
complete_task MCP tool implementation
"""
from sqlmodel import Session, select
from backend.src.models.task import Task  # Using src models to be consistent
from backend.src.database import engine  # Using src database connection
from typing import Dict, Any
import asyncio

async def complete_task(user_id: str, task_id: str) -> Dict[str, Any]:
    """
    Marks a task as completed.
    """
    try:
        with Session(engine) as session:
            # Get the task by ID and user ID
            statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
            task = session.exec(statement).first()

            if not task:
                return {
                    "success": False,
                    "error": {
                        "type": "not_found",
                        "message": f"Task with id {task_id} not found for user {user_id}"
                    }
                }

            # Update the task to completed
            task.completed = True

            # Update the timestamp
            from datetime import datetime
            task.updated_at = datetime.utcnow()

            session.add(task)
            session.commit()
            session.refresh(task)

            return {
                "success": True,
                "result": {
                    "message": "Task marked as completed"
                }
            }
    except Exception as e:
        return {
            "success": False,
            "error": {
                "type": "database_error",
                "message": str(e)
            }
        }

# Register the tool
from .registry import register_tool
register_tool("complete_task")(complete_task)