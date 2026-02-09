import React from 'react';

const TaskSortControls = ({ onSortChange, currentSort }) => {
  const handleSortChange = (criteria) => {
    onSortChange({ criteria });
  };

  return (
    <div className="task-sort-controls">
      <h4>Sort Tasks</h4>
      
      <div className="sort-options">
        <button 
          className={`btn ${currentSort?.criteria === 'due_date' ? 'btn-primary' : 'btn-outline'}`}
          onClick={() => handleSortChange('due_date')}
        >
          Sort by Due Date
        </button>
        
        <button 
          className={`btn ${currentSort?.criteria === 'priority' ? 'btn-primary' : 'btn-outline'}`}
          onClick={() => handleSortChange('priority')}
        >
          Sort by Priority
        </button>
        
        <button 
          className={`btn ${currentSort?.criteria === 'alphabetical' ? 'btn-primary' : 'btn-outline'}`}
          onClick={() => handleSortChange('alphabetical')}
        >
          Sort Alphabetically
        </button>
      </div>
    </div>
  );
};

export default TaskSortControls;