/**
 * EnhancedTaskItem Component
 * Individual task display with all new features
 */

"use client";

import { useState } from "react";
import { useMutation, useQueryClient } from "@tanstack/react-query";
import { taskApi } from "@/lib/api";
import type { Task } from "../types/task";

interface EnhancedTaskItemProps {
  task: Task;
  userId: string;
}

export function EnhancedTaskItem({ task, userId }: EnhancedTaskItemProps) {
  const queryClient = useQueryClient();
  const [showDeleteConfirm, setShowDeleteConfirm] = useState(false);

  // Toggle completion mutation
  const toggleMutation = useMutation({
    mutationFn: () =>
      taskApi.toggleComplete(userId, task.id, { completed: !task.completed }),
    onMutate: async () => {
      // Optimistic update
      await queryClient.cancelQueries({ queryKey: ["tasks"] });
      const previous = queryClient.getQueryData(["tasks"]);
      queryClient.setQueryData(["tasks"], (old: Task[] | undefined) =>
        old?.map((t) =>
          t.id === task.id ? { ...t, completed: !t.completed } : t
        )
      );
      return { previous };
    },
    onError: (err, variables, context) => {
      // Rollback on error
      queryClient.setQueryData(["tasks"], context?.previous);
    },
    onSettled: () => {
      queryClient.invalidateQueries({ queryKey: ["tasks"] });
    },
  });

  // Delete mutation
  const deleteMutation = useMutation({
    mutationFn: () => taskApi.delete(userId, task.id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["tasks"] });
      setShowDeleteConfirm(false);
    },
  });

  // Helper to format dates
  const formatDate = (dateString: string | null) => {
    if (!dateString) return null;
    const date = new Date(dateString);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
  };

  // Priority badge styling
  const priorityClass = {
    high: 'bg-red-500/30 text-red-100',
    medium: 'bg-yellow-500/30 text-yellow-100',
    low: 'bg-green-500/30 text-green-100',
  }[task.priority] || 'bg-gray-500/30 text-gray-100';

  return (
    <div className={`enhanced-task-item ${task.completed ? 'task-completed' : ''} bg-white/10 backdrop-blur-lg border border-white/20 shadow-lg rounded-xl p-lg transition-all duration-300 hover:shadow-xl`}>
      <div className="task-item-content">
        {/* Completion checkbox and title row */}
        <div className="flex items-start gap-3">
          <input
            type="checkbox"
            checked={task.completed}
            onChange={() => toggleMutation.mutate()}
            disabled={toggleMutation.isPending}
            className="task-checkbox w-5 h-5 mt-1 rounded-md border-2 border-white/30 bg-white/20 checked:bg-primary-500 checked:border-primary-500 focus:outline-none focus:ring-2 focus:ring-primary-300 focus:ring-opacity-50"
          />

          <div className="flex-1">
            <div className="flex flex-wrap items-center gap-2 mb-1">
              <h3 className={`task-title ${task.completed ? 'completed text-secondary-300' : 'text-white'} font-semibold text-lg`}>
                {task.title}
              </h3>
              
              {/* Priority badge */}
              <span className={`px-2 py-1 rounded-full text-xs font-medium ${priorityClass}`}>
                {task.priority.charAt(0).toUpperCase() + task.priority.slice(1)}
              </span>
              
              {/* Recurring indicator */}
              {task.is_recurring && (
                <span className="px-2 py-1 rounded-full text-xs font-medium bg-blue-500/30 text-blue-100">
                  Recurring
                </span>
              )}
            </div>

            {/* Description */}
            {task.description && (
              <p className={`task-description ${task.completed ? 'completed text-secondary-400' : 'text-secondary-200'} text-sm mt-1`}>
                {task.description}
              </p>
            )}

            {/* Tags */}
            {task.tags && task.tags.length > 0 && (
              <div className="mt-2 flex flex-wrap gap-1">
                {task.tags.map((tag, index) => (
                  <span 
                    key={index} 
                    className="inline-block bg-primary-500/20 text-primary-200 px-2 py-1 rounded-full text-xs"
                  >
                    #{tag}
                  </span>
                ))}
              </div>
            )}

            {/* Dates */}
            <div className="mt-2 flex flex-wrap gap-3 text-xs text-secondary-300">
              {task.due_at && (
                <div className="flex items-center">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-3 w-3 mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" />
                  </svg>
                  Due: {formatDate(task.due_at)}
                </div>
              )}
              
              {task.remind_at && (
                <div className="flex items-center">
                  <svg xmlns="http://www.w3.org/2000/svg" className="h-3 w-3 mr-1" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
                  </svg>
                  Remind: {formatDate(task.remind_at)}
                </div>
              )}
            </div>
          </div>

          {/* Action buttons */}
          <div className="task-actions flex flex-col gap-sm">
            <button
              onClick={() => {
                if (typeof window !== "undefined") {
                  window.location.href = `/tasks/${task.id}`;
                }
              }}
              className="btn btn-outline bg-white/20 text-white border-white/30 hover:bg-white/30 hover:border-white/40 transition-all duration-300 p-2"
              disabled={toggleMutation.isPending}
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 text-primary-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" width="16" height="16">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
              </svg>
            </button>
            <button
              onClick={() => setShowDeleteConfirm(true)}
              disabled={deleteMutation.isPending || toggleMutation.isPending}
              className="btn btn-outline bg-white/20 text-white border-white/30 hover:bg-red-500/30 hover:border-red-400/40 transition-all duration-300 p-2"
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-4 w-4 text-red-300" fill="none" viewBox="0 0 24 24" stroke="currentColor" width="16" height="16">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
              </svg>
            </button>
          </div>
        </div>
      </div>

      {/* Delete confirmation */}
      {showDeleteConfirm && (
        <div className="task-delete-confirmation card p-md mt-md bg-white/10 backdrop-blur-sm border border-white/20 rounded-lg">
          <p className="mb-md text-secondary-200">Are you sure you want to delete this task?</p>
          <div className="task-delete-actions flex gap-md">
            <button
              onClick={() => deleteMutation.mutate()}
              disabled={deleteMutation.isPending}
              className="btn btn-danger flex-1 bg-gradient-to-r from-red-500 to-red-600 hover:from-red-600 hover:to-red-700 text-white font-semibold shadow-md hover:shadow-lg transition-all duration-300"
            >
              {deleteMutation.isPending ? (
                <>
                  <svg className="animate-spin -ml-1 mr-2 h-4 w-4 text-white" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
                  </svg>
                  Deleting...
                </>
              ) : "Yes, Delete"}
            </button>
            <button
              onClick={() => setShowDeleteConfirm(false)}
              disabled={deleteMutation.isPending}
              className="btn btn-secondary flex-1 bg-gradient-to-r from-secondary-500 to-secondary-600 hover:from-secondary-600 hover:to-secondary-700 text-white font-semibold shadow-md hover:shadow-lg transition-all duration-300"
            >
              Cancel
            </button>
          </div>
        </div>
      )}
    </div>
  );
}