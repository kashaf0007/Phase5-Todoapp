import React from 'react';

const ReminderNotification = ({ reminder, onDismiss, onMarkAsRead }) => {
  const formatDate = (dateString) => {
    if (!dateString) return 'Invalid date';
    const date = new Date(dateString);
    return date.toLocaleString();
  };

  return (
    <div className="reminder-notification">
      <div className="notification-content">
        <h4>Task Reminder</h4>
        <p><strong>Task:</strong> {reminder.task_title || `Task #${reminder.task_id}`}</p>
        <p><strong>Time:</strong> {formatDate(reminder.scheduled_time)}</p>
        {reminder.due_at && (
          <p><strong>Due:</strong> {formatDate(reminder.due_at)}</p>
        )}
      </div>
      
      <div className="notification-actions">
        <button 
          className="btn btn-primary"
          onClick={() => onMarkAsRead(reminder.id)}
        >
          Mark as Read
        </button>
        <button 
          className="btn btn-secondary"
          onClick={() => onDismiss(reminder.id)}
        >
          Dismiss
        </button>
      </div>
    </div>
  );
};

export default ReminderNotification;