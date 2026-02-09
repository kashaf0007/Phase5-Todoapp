import React, { useState } from 'react';

const TaskForm = ({ onSubmit, onCancel, initialData = {} }) => {
  const [title, setTitle] = useState(initialData.title || '');
  const [description, setDescription] = useState(initialData.description || '');
  const [priority, setPriority] = useState(initialData.priority || 'medium');
  const [tags, setTags] = useState(initialData.tags ? initialData.tags.join(', ') : '');
  const [dueAt, setDueAt] = useState(initialData.due_at || '');
  const [remindAt, setRemindAt] = useState(initialData.remind_at || '');
  const [isRecurring, setIsRecurring] = useState(initialData.is_recurring || false);
  const [recurrencePattern, setRecurrencePattern] = useState(initialData.recurrence_pattern || 'daily');

  const handleSubmit = (e) => {
    e.preventDefault();
    
    const taskData = {
      title,
      description,
      priority,
      tags: tags.split(',').map(tag => tag.trim()).filter(tag => tag !== ''),
      due_at: dueAt || null,
      remind_at: remindAt || null,
      is_recurring: isRecurring,
      recurrence_pattern: isRecurring ? recurrencePattern : null
    };

    onSubmit(taskData);
  };

  return (
    <form onSubmit={handleSubmit} className="task-form">
      <div className="form-group">
        <label htmlFor="title">Title *</label>
        <input
          type="text"
          id="title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          required
          className="form-control"
        />
      </div>

      <div className="form-group">
        <label htmlFor="description">Description</label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          className="form-control"
        />
      </div>

      <div className="form-group">
        <label htmlFor="priority">Priority</label>
        <select
          id="priority"
          value={priority}
          onChange={(e) => setPriority(e.target.value)}
          className="form-control"
        >
          <option value="low">Low</option>
          <option value="medium">Medium</option>
          <option value="high">High</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="tags">Tags (comma separated)</label>
        <input
          type="text"
          id="tags"
          value={tags}
          onChange={(e) => setTags(e.target.value)}
          placeholder="work, personal, urgent"
          className="form-control"
        />
      </div>

      <div className="form-group">
        <label htmlFor="dueAt">Due Date</label>
        <input
          type="datetime-local"
          id="dueAt"
          value={dueAt}
          onChange={(e) => setDueAt(e.target.value)}
          className="form-control"
        />
      </div>

      <div className="form-group">
        <label htmlFor="remindAt">Reminder Time</label>
        <input
          type="datetime-local"
          id="remindAt"
          value={remindAt}
          onChange={(e) => setRemindAt(e.target.value)}
          className="form-control"
        />
      </div>

      <div className="form-check mb-3">
        <input
          type="checkbox"
          id="isRecurring"
          checked={isRecurring}
          onChange={(e) => setIsRecurring(e.target.checked)}
          className="form-check-input"
        />
        <label htmlFor="isRecurring" className="form-check-label">
          Recurring Task
        </label>
      </div>

      {isRecurring && (
        <div className="form-group">
          <label htmlFor="recurrencePattern">Recurrence Pattern</label>
          <select
            id="recurrencePattern"
            value={recurrencePattern}
            onChange={(e) => setRecurrencePattern(e.target.value)}
            className="form-control"
          >
            <option value="daily">Daily</option>
            <option value="weekly">Weekly</option>
            <option value="monthly">Monthly</option>
          </select>
        </div>
      )}

      <div className="button-group">
        <button type="submit" className="btn btn-primary">Save Task</button>
        <button type="button" onClick={onCancel} className="btn btn-secondary">Cancel</button>
      </div>
    </form>
  );
};

export default TaskForm;