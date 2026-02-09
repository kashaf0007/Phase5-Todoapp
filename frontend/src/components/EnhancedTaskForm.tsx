/**
 * EnhancedTaskForm Component
 * Form for creating/editing tasks with all new features
 */

"use client";

import { useState, FormEvent } from "react";
import type { TaskCreate } from "../types/task";

interface EnhancedTaskFormProps {
  onSubmit: (task: TaskCreate) => void;
  onCancel: () => void;
  loading?: boolean;
  initialData?: Partial<TaskCreate>;
}

export function EnhancedTaskForm({
  onSubmit,
  onCancel,
  loading = false,
  initialData,
}: EnhancedTaskFormProps) {
  const [title, setTitle] = useState(initialData?.title || "");
  const [description, setDescription] = useState(initialData?.description || "");
  const [priority, setPriority] = useState(initialData?.priority || "medium");
  const [tags, setTags] = useState<string[]>(initialData?.tags || []);
  const [currentTag, setCurrentTag] = useState("");
  const [dueAt, setDueAt] = useState(initialData?.due_at || "");
  const [remindAt, setRemindAt] = useState(initialData?.remind_at || "");
  const [isRecurring, setIsRecurring] = useState(initialData?.is_recurring || false);
  const [recurrencePattern, setRecurrencePattern] = useState(initialData?.recurrence_pattern || "weekly");
  const [error, setError] = useState("");

  const handleAddTag = () => {
    if (currentTag.trim() && !tags.includes(currentTag.trim())) {
      setTags([...tags, currentTag.trim()]);
      setCurrentTag("");
    }
  };

  const handleRemoveTag = (index: number) => {
    setTags(tags.filter((_, i) => i !== index));
  };

  const handleSubmit = (e: FormEvent) => {
    e.preventDefault();
    setError("");

    // Validation
    if (!title.trim()) {
      setError("Title is required");
      return;
    }

    if (title.length > 255) {
      setError("Title must be 255 characters or less");
      return;
    }

    if (description && description.length > 2000) {
      setError("Description must be 2000 characters or less");
      return;
    }

    // Submit
    onSubmit({
      title: title.trim(),
      description: description.trim() || undefined,
      priority,
      tags: tags.length > 0 ? tags : undefined,
      due_at: dueAt || undefined,
      remind_at: remindAt || undefined,
      is_recurring: isRecurring,
      recurrence_pattern: isRecurring ? recurrencePattern : undefined,
    });
  };

  return (
    <form onSubmit={handleSubmit} className="enhanced-task-form card bg-white/10 backdrop-blur-lg border border-white/20 shadow-xl rounded-xl p-lg">
      {error && (
        <div className="error-message mb-lg bg-red-500/20 border border-red-400/30 text-red-100 backdrop-blur-sm rounded-lg p-md">
          {error}
        </div>
      )}

      <div className="form-group mb-lg">
        <label htmlFor="title" className="form-label mb-sm text-secondary-200">Title *</label>
        <input
          id="title"
          type="text"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          placeholder="Task title"
          required
          disabled={loading}
          maxLength={255}
          className="form-input w-full bg-white/20 border-white/30 text-white placeholder:text-white/60 focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
        />
        <div className="flex justify-between mt-sm">
          <small className="text-secondary-300 text-xs">Required</small>
          <small className="char-count text-secondary-300 text-xs">
            {title.length}/255 characters
          </small>
        </div>
      </div>

      <div className="form-group mb-lg">
        <label htmlFor="description" className="form-label mb-sm text-secondary-200">Description (optional)</label>
        <textarea
          id="description"
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          placeholder="Task description"
          disabled={loading}
          maxLength={2000}
          rows={3}
          className="form-input w-full bg-white/20 border-white/30 text-white placeholder:text-white/60 focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
        />
        <div className="flex justify-between mt-sm">
          <small className="text-secondary-300 text-xs">Optional</small>
          <small className="char-count text-secondary-300 text-xs">
            {description.length}/2000 characters
          </small>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-lg">
        <div className="form-group">
          <label htmlFor="priority" className="form-label mb-sm text-secondary-200">Priority</label>
          <select
            id="priority"
            value={priority}
            onChange={(e) => setPriority(e.target.value)}
            disabled={loading}
            className="form-select w-full bg-white/20 border-white/30 text-white focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
          >
            <option value="low">Low</option>
            <option value="medium">Medium</option>
            <option value="high">High</option>
          </select>
        </div>

        <div className="form-group">
          <label className="form-label mb-sm text-secondary-200">Tags</label>
          <div className="flex gap-2">
            <input
              type="text"
              value={currentTag}
              onChange={(e) => setCurrentTag(e.target.value)}
              placeholder="Add a tag"
              disabled={loading}
              className="form-input flex-1 bg-white/20 border-white/30 text-white placeholder:text-white/60 focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
              onKeyDown={(e) => {
                if (e.key === 'Enter') {
                  e.preventDefault();
                  handleAddTag();
                }
              }}
            />
            <button
              type="button"
              onClick={handleAddTag}
              disabled={loading || !currentTag.trim()}
              className="btn btn-outline bg-white/20 text-white border-white/30 hover:bg-white/30 hover:border-white/40 transition-all duration-300"
            >
              Add
            </button>
          </div>
          
          {/* Display tags */}
          <div className="mt-2 flex flex-wrap gap-2">
            {tags.map((tag, index) => (
              <span 
                key={index} 
                className="inline-flex items-center bg-primary-500/30 text-primary-100 px-2 py-1 rounded-full text-sm"
              >
                {tag}
                <button
                  type="button"
                  onClick={() => handleRemoveTag(index)}
                  className="ml-1 text-primary-200 hover:text-white"
                >
                  ×
                </button>
              </span>
            ))}
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mb-lg">
        <div className="form-group">
          <label htmlFor="dueAt" className="form-label mb-sm text-secondary-200">Due Date</label>
          <input
            id="dueAt"
            type="datetime-local"
            value={dueAt}
            onChange={(e) => setDueAt(e.target.value)}
            disabled={loading}
            className="form-input w-full bg-white/20 border-white/30 text-white placeholder:text-white/60 focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
          />
        </div>

        <div className="form-group">
          <label htmlFor="remindAt" className="form-label mb-sm text-secondary-200">Reminder Date</label>
          <input
            id="remindAt"
            type="datetime-local"
            value={remindAt}
            onChange={(e) => setRemindAt(e.target.value)}
            disabled={loading}
            className="form-input w-full bg-white/20 border-white/30 text-white placeholder:text-white/60 focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
          />
        </div>
      </div>

      <div className="form-group mb-lg">
        <div className="flex items-center">
          <input
            id="isRecurring"
            type="checkbox"
            checked={isRecurring}
            onChange={(e) => setIsRecurring(e.target.checked)}
            disabled={loading}
            className="form-checkbox w-4 h-4 rounded border-white/30 bg-white/20 checked:bg-primary-500 checked:border-primary-500 focus:outline-none focus:ring-2 focus:ring-primary-300 focus:ring-opacity-50"
          />
          <label htmlFor="isRecurring" className="ml-2 form-label text-secondary-200">Recurring Task</label>
        </div>
        
        {isRecurring && (
          <div className="mt-3 ml-6">
            <label htmlFor="recurrencePattern" className="form-label mb-sm text-secondary-200">Recurrence Pattern</label>
            <select
              id="recurrencePattern"
              value={recurrencePattern}
              onChange={(e) => setRecurrencePattern(e.target.value)}
              disabled={loading}
              className="form-select w-full bg-white/20 border-white/30 text-white focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
            >
              <option value="daily">Daily</option>
              <option value="weekly">Weekly</option>
              <option value="monthly">Monthly</option>
              <option value="yearly">Yearly</option>
            </select>
          </div>
        )}
      </div>

      <div className="task-form-actions flex gap-md">
        <button
          type="submit"
          disabled={loading}
          className="btn btn-primary flex-1 bg-gradient-to-r from-primary-500 to-primary-600 hover:from-primary-600 hover:to-primary-700 text-white font-semibold shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-0.5"
        >
          {loading ? (
            <>
              <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              Saving...
            </>
          ) : "Save Task"}
        </button>
        <button
          type="button"
          onClick={onCancel}
          disabled={loading}
          className="btn btn-secondary flex-1 bg-gradient-to-r from-secondary-500 to-secondary-600 hover:from-secondary-600 hover:to-secondary-700 text-white font-semibold shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-0.5"
        >
          Cancel
        </button>
      </div>
    </form>
  );
}