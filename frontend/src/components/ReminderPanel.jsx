import React from 'react';

const ReminderPanel = ({ reminders, onReminderClick }) => {
  const formatDate = (dateString) => {
    if (!dateString) return 'Invalid date';
    const date = new Date(dateString);
    return date.toLocaleString();
  };

  return (
    <div className="reminder-panel">
      <h3>Upcoming Reminders</h3>
      
      {reminders.length === 0 ? (
        <p>No upcoming reminders.</p>
      ) : (
        <ul className="reminder-list">
          {reminders.map(reminder => (
            <li 
              key={reminder.id} 
              className={`reminder-item ${reminder.sent ? 'sent' : 'pending'}`}
              onClick={() => onReminderClick(reminder)}
            >
              <div className="reminder-task">
                <strong>{reminder.task_title || `Task #${reminder.task_id}`}</strong>
              </div>
              <div className="reminder-time">
                Scheduled: {formatDate(reminder.scheduled_time)}
              </div>
              <div className="reminder-status">
                Status: {reminder.sent ? 'Sent' : 'Pending'}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default ReminderPanel;