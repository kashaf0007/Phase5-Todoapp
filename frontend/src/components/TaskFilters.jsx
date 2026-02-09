import React from 'react';

const TaskFilters = ({ onFilterChange, currentFilter }) => {
  const handleFilterChange = (type, value) => {
    onFilterChange({ type, value });
  };

  return (
    <div className="task-filters">
      <h4>Filter Tasks</h4>
      
      <div className="filter-group">
        <label>Status:</label>
        <select 
          value={currentFilter?.type === 'status' ? currentFilter.value : ''} 
          onChange={(e) => handleFilterChange('status', e.target.value)}
        >
          <option value="">All</option>
          <option value="pending">Pending</option>
          <option value="in_progress">In Progress</option>
          <option value="completed">Completed</option>
        </select>
      </div>
      
      <div className="filter-group">
        <label>Priority:</label>
        <select 
          value={currentFilter?.type === 'priority' ? currentFilter.value : ''} 
          onChange={(e) => handleFilterChange('priority', e.target.value)}
        >
          <option value="">All</option>
          <option value="high">High</option>
          <option value="medium">Medium</option>
          <option value="low">Low</option>
        </select>
      </div>
      
      <div className="filter-group">
        <label>Tag:</label>
        <input 
          type="text" 
          placeholder="Enter tag to filter"
          value={currentFilter?.type === 'tag' ? currentFilter.value : ''}
          onChange={(e) => handleFilterChange('tag', e.target.value)}
        />
      </div>
      
      <button 
        className="btn btn-secondary"
        onClick={() => onFilterChange(null)}
      >
        Clear Filters
      </button>
    </div>
  );
};

export default TaskFilters;