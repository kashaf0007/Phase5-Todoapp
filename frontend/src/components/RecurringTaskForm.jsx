import React, { useState } from 'react';

const RecurringTaskForm = ({ onSubmit, onCancel, initialData = {} }) => {
  const [patternType, setPatternType] = useState(initialData.pattern_type || 'daily');
  const [interval, setInterval] = useState(initialData.interval || 1);
  const [endsOn, setEndsOn] = useState(initialData.ends_on || '');
  const [occurrences, setOccurrences] = useState(initialData.occurrences || null);
  const [exceptions, setExceptions] = useState(initialData.exceptions ? initialData.exceptions.join(', ') : '');

  const handleSubmit = (e) => {
    e.preventDefault();
    
    const patternData = {
      pattern_type: patternType,
      interval: parseInt(interval),
      ends_on: endsOn || null,
      occurrences: occurrences ? parseInt(occurrences) : null,
      exceptions: exceptions.split(',').map(ex => ex.trim()).filter(ex => ex !== '')
    };

    onSubmit(patternData);
  };

  return (
    <form onSubmit={handleSubmit} className="recurring-task-form">
      <h3>Recurring Task Settings</h3>
      
      <div className="form-group">
        <label htmlFor="patternType">Pattern Type</label>
        <select
          id="patternType"
          value={patternType}
          onChange={(e) => setPatternType(e.target.value)}
          className="form-control"
        >
          <option value="daily">Daily</option>
          <option value="weekly">Weekly</option>
          <option value="monthly">Monthly</option>
        </select>
      </div>

      <div className="form-group">
        <label htmlFor="interval">Interval (every N {patternType === 'daily' ? 'days' : patternType === 'weekly' ? 'weeks' : 'months'})</label>
        <input
          type="number"
          id="interval"
          value={interval}
          onChange={(e) => setInterval(e.target.value)}
          min="1"
          className="form-control"
        />
      </div>

      <div className="form-group">
        <label htmlFor="endsOn">Ends On (optional)</label>
        <input
          type="date"
          id="endsOn"
          value={endsOn}
          onChange={(e) => setEndsOn(e.target.value)}
          className="form-control"
        />
      </div>

      <div className="form-group">
        <label htmlFor="occurrences">Number of Occurrences (optional)</label>
        <input
          type="number"
          id="occurrences"
          value={occurrences}
          onChange={(e) => setOccurrences(e.target.value)}
          min="1"
          className="form-control"
        />
      </div>

      <div className="form-group">
        <label htmlFor="exceptions">Exceptions (comma separated dates, e.g., 2023-12-25, 2024-01-01)</label>
        <input
          type="text"
          id="exceptions"
          value={exceptions}
          onChange={(e) => setExceptions(e.target.value)}
          placeholder="2023-12-25, 2024-01-01"
          className="form-control"
        />
      </div>

      <div className="form-note">
        <p><small>Note: Set either 'Ends On' or 'Number of Occurrences', not both.</small></p>
      </div>

      <div className="button-group">
        <button type="submit" className="btn btn-primary">Save Recurring Pattern</button>
        <button type="button" onClick={onCancel} className="btn btn-secondary">Cancel</button>
      </div>
    </form>
  );
};

export default RecurringTaskForm;