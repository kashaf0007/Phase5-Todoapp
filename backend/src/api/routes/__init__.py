"""
Routes package
Contains all API endpoint routers.
"""

from . import health, tasks, auth, chat, recurring, reminders, tags, task_events

__all__ = ["health", "tasks", "auth", "chat", "recurring", "reminders", "tags", "task_events"]
