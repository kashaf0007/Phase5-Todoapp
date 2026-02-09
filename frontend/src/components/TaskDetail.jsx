import React from 'react';

const TaskDetail = ({ task, onEdit, onDelete }) => {
  if (!task) {
    return <div>Select a task to view details</div>;
  }

  const formatDate = (dateString) => {
    if (!dateString) return 'Not set';
    const date = new Date(dateString);
    return date.toLocaleString();
  };

  return (
    <div className="task-detail">
      <h2>{task.title}</h2>
      
      <div className="task-meta">
        <p><strong>Description:</strong> {task.description || 'No description'}</p>
        
        <p>
          <strong>Status:</strong> 
          <span className={`status-badge ${task.status}`}>
            {task.status.charAt(0).toUpperCase() + task.status.slice(1)}
          </span>
        </p>
        
        <p>
          <strong>Priority:</strong> 
          <span className={`priority-badge ${task.priority}`}>
            {task.priority.charAt(0).toUpperCase() + task.priority.slice(1)}
          </span>
        </p>
        
        {task.tags && task.tags.length > 0 && (
          <p>
            <strong>Tags:</strong>
            {task.tags.map((tag, index) => (
              <span key={index} className="tag-badge">{tag}</span>
            ))}
          </p>
        )}
        
        <p><strong>Due Date:</strong> {formatDate(task.due_at)}</p>
        <p><strong>Reminder Time:</strong> {formatDate(task.remind_at)}</p>
        
        {task.is_recurring && (
          <p>
            <strong>Recurring:</strong> Yes, {task.recurrence_pattern}
          </p>
        )}
        
        <p><strong>Created:</strong> {formatDate(task.created_at)}</p>
        <p><strong>Updated:</strong> {formatDate(task.updated_at)}</p>
        {task.completed_at && <p><strong>Completed:</strong> {formatDate(task.completed_at)}</p>}
      </div>

      <div className="task-actions">
        <button onClick={() => onEdit(task)} className="btn btn-primary">Edit</button>
        <button onClick={() => onDelete(task.id)} className="btn btn-danger">Delete</button>
      </div>
    </div>
  );
};

export default TaskDetail;