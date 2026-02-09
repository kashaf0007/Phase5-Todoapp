"""
Logging utility for the event-driven task management system.
Provides centralized logging for all services.
"""
import logging
import sys
from datetime import datetime
from typing import Any, Dict


class Logger:
    """
    Centralized logging utility for the application.
    """
    
    def __init__(self, name: str = "TaskManagementApp", level: int = logging.INFO):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)
        
        # Prevent adding multiple handlers if logger already exists
        if not self.logger.handlers:
            # Create console handler
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setLevel(level)
            
            # Create formatter
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            console_handler.setFormatter(formatter)
            
            # Add handler to logger
            self.logger.addHandler(console_handler)
    
    def debug(self, message: str, extra: Dict[str, Any] = None):
        """Log a debug message."""
        self._log(logging.DEBUG, message, extra)
    
    def info(self, message: str, extra: Dict[str, Any] = None):
        """Log an info message."""
        self._log(logging.INFO, message, extra)
    
    def warning(self, message: str, extra: Dict[str, Any] = None):
        """Log a warning message."""
        self._log(logging.WARNING, message, extra)
    
    def error(self, message: str, extra: Dict[str, Any] = None):
        """Log an error message."""
        self._log(logging.ERROR, message, extra)
    
    def critical(self, message: str, extra: Dict[str, Any] = None):
        """Log a critical message."""
        self._log(logging.CRITICAL, message, extra)
    
    def exception(self, message: str, extra: Dict[str, Any] = None):
        """Log an exception with traceback."""
        self.logger.exception(message, extra=extra)
    
    def _log(self, level: int, message: str, extra: Dict[str, Any] = None):
        """Internal method to log messages."""
        if extra:
            self.logger.log(level, message, extra=extra)
        else:
            self.logger.log(level, message)


# Global logger instance
app_logger = Logger()


def get_logger(name: str = "TaskManagementApp") -> Logger:
    """
    Get a logger instance.
    
    Args:
        name: Name of the logger (defaults to "TaskManagementApp")
        
    Returns:
        Logger instance
    """
    return Logger(name)