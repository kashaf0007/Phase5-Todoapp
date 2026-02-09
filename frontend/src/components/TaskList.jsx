import React from 'react';

const TaskList = ({ tasks, onTaskClick, onTaskToggle, filter, sort }) => {
  // Filter tasks based on status, priority, or tags
  let filteredTasks = tasks;
  if (filter) {
    if (filter.type === 'status') {
      filteredTasks = tasks.filter(task => task.status === filter.value);
    } else if (filter.type === 'priority') {
      filteredTasks = tasks.filter(task => task.priority === filter.value);
    } else if (filter.type === 'tag') {
      filteredTasks = tasks.filter(task => 
        task.tags && task.tags.includes(filter.value)
      );
    }
  }

  // Sort tasks based on criteria
  let sortedTasks = [...filteredTasks];
  if (sort) {
    switch (sort.criteria) {
      case 'due_date':
        sortedTasks.sort((a, b) => new Date(a.due_at || Infinity) - new Date(b.due_at || Infinity));
        break;
      case 'priority':
        const priorityOrder = { 'high': 3, 'medium': 2, 'low': 1 };
        sortedTasks.sort((a, b) => priorityOrder[b.priority] - priorityOrder[a.priority]);
        break;
      case 'alphabetical':
        sortedTasks.sort((a, b) => a.title.localeCompare(b.title));
        break;
      default:
        break;
    }
  }

  const formatDate = (dateString) => {
    if (!dateString) return '';
    const date = new Date(dateString);
    return date.toLocaleDateString();
  };

  const getPriorityClass = (priority) => {
    switch (priority) {
      case 'high': return 'priority-high';
      case 'medium': return 'priority-medium';
      case 'low': return 'priority-low';
      default: return '';
    }
  };

  return (
    <div className="task-list">
      <h3>Tasks ({sortedTasks.length})</h3>
      
      {sortedTasks.length === 0 ? (
        <p>No tasks found.</p>
      ) : (
        <ul className="task-items">
          {sortedTasks.map(task => (
            <li 
              key={task.id} 
              className={`task-item ${task.status} ${getPriorityClass(task.priority)} ${task.completed ? 'completed' : ''}`}
              onClick={() => onTaskClick(task)}
            >
              <div className="task-header">
                <input
                  type="checkbox"
                  checked={task.completed}
                  onChange={(e) => onTaskToggle(task, e.target.checked)}
                  className="task-completion-checkbox"
                />
                <h4 className="task-title">{task.title}</h4>
                {task.is_recurring && (
                  <span className="recurring-indicator" title="Recurring task">
                    ↻
                  </span>
                )}
              </div>
              
              <div className="task-meta">
                {task.description && (
                  <p className="task-description">{task.description.substring(0, 100)}{task.description.length > 100 ? '...' : ''}</p>
                )}
                
                <div className="task-details">
                  <span className={`status-badge ${task.status}`}>
                    {task.status.charAt(0).toUpperCase() + task.status.slice(1)}
                  </span>
                  
                  <span className={`priority-badge ${getPriorityClass(task.priority)}`}>
                    {task.priority.charAt(0).toUpperCase() + task.priority.slice(1)}
                  </span>
                  
                  {task.due_at && (
                    <span className="due-date">
                      Due: {formatDate(task.due_at)}
                    </span>
                  )}
                  
                  {task.remind_at && (
                    <span className="reminder-time">
                      Reminder: {formatDate(task.remind_at)}
                    </span>
                  )}
                </div>
                
                {task.tags && task.tags.length > 0 && (
                  <div className="task-tags">
                    {task.tags.map((tag, index) => (
                      <span key={index} className="tag-badge">{tag}</span>
                    ))}
                  </div>
                )}
              </div>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};

export default TaskList;