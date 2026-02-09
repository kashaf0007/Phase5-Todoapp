/**
 * EnhancedTaskList Component
 * Displays list of tasks with search, filter, and sort capabilities
 */

"use client";

import { useState, useMemo } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { useAuth } from "@/lib/auth-client";
import { taskApi } from "@/lib/api";
import { EnhancedTaskItem } from "./EnhancedTaskItem";
import { EnhancedTaskForm } from "./EnhancedTaskForm";
import ChatInterface from './ChatInterface';
import type { Task, TaskCreate } from "../types/task";

export function EnhancedTaskList() {
  const { user } = useAuth();
  const queryClient = useQueryClient();
  const [showForm, setShowForm] = useState(false);
  const [error, setError] = useState("");
  
  // State for search, filter, and sort
  const [searchTerm, setSearchTerm] = useState("");
  const [filterPriority, setFilterPriority] = useState<string>("all");
  const [filterStatus, setFilterStatus] = useState<string>("all");
  const [sortBy, setSortBy] = useState<string>("created_at");
  const [sortOrder, setSortOrder] = useState<"asc" | "desc">("desc");

  // Fetch tasks using React Query
  // Use search API when search term is present, otherwise use list API
  const {
    data: tasks,
    isLoading,
    error: fetchError,
  } = useQuery({
    queryKey: ["tasks", searchTerm],
    queryFn: () => {
      if (searchTerm) {
        return taskApi.search(user?.id || "", searchTerm);
      }
      return taskApi.list(user?.id || "");
    },
    enabled: !!user?.id,
  });

  // Create task mutation
  const createMutation = useMutation({
    mutationFn: (newTask: TaskCreate) => taskApi.create(user?.id || "", newTask),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["tasks"] });
      setShowForm(false);
      setError("");
    },
    onError: (err: Error) => {
      setError(err.message || "Failed to create task");
    },
  });

  const handleCreateTask = (taskData: TaskCreate) => {
    createMutation.mutate(taskData);
  };

  // Filter and sort tasks
  const filteredAndSortedTasks = useMemo(() => {
    if (!tasks) return [];

    // Apply search filter
    let result = tasks.filter(task => 
      task.title.toLowerCase().includes(searchTerm.toLowerCase()) ||
      (task.description && task.description.toLowerCase().includes(searchTerm.toLowerCase())) ||
      (task.tags && task.tags.some(tag => 
        tag.toLowerCase().includes(searchTerm.toLowerCase())
      ))
    );

    // Apply priority filter
    if (filterPriority !== "all") {
      result = result.filter(task => task.priority === filterPriority);
    }

    // Apply status filter
    if (filterStatus !== "all") {
      if (filterStatus === "completed") {
        result = result.filter(task => task.completed);
      } else if (filterStatus === "active") {
        result = result.filter(task => !task.completed);
      }
    }

    // Apply sorting
    result.sort((a, b) => {
      let aValue: any, bValue: any;

      switch (sortBy) {
        case "title":
          aValue = a.title.toLowerCase();
          bValue = b.title.toLowerCase();
          break;
        case "priority":
          // Define priority order: high > medium > low
          const priorityOrder = { high: 3, medium: 2, low: 1 };
          aValue = priorityOrder[a.priority as keyof typeof priorityOrder];
          bValue = priorityOrder[b.priority as keyof typeof priorityOrder];
          break;
        case "due_at":
          aValue = a.due_at ? new Date(a.due_at).getTime() : Infinity;
          bValue = b.due_at ? new Date(b.due_at).getTime() : Infinity;
          break;
        case "created_at":
        default:
          aValue = new Date(a.created_at).getTime();
          bValue = new Date(b.created_at).getTime();
      }

      if (sortOrder === "asc") {
        return aValue > bValue ? 1 : -1;
      } else {
        return aValue < bValue ? 1 : -1;
      }
    });

    return result;
  }, [tasks, searchTerm, filterPriority, filterStatus, sortBy, sortOrder]);

  // Loading state
  if (isLoading) {
    return (
      <div className="enhanced-task-list-container">
        <div className="task-list-loading flex flex-column justify-center align-center">
          <div className="spinner"></div>
          <p className="mt-md text-secondary-200">Loading your tasks...</p>
        </div>

        {/* Show ChatInterface even during loading */}
        <div className="chat-interface-container mt-lg" style={{ marginTop: '2rem' }}>
          <h2 className="text-xl font-semibold text-white mb-4">AI Assistant</h2>
          <ChatInterface userId={user?.id || ""} />
        </div>
      </div>
    );
  }

  // Error state
  if (fetchError) {
    return (
      <div className="enhanced-task-list-container">
        <div className="card p-lg mt-lg bg-white/10 backdrop-blur-lg border border-white/20 shadow-xl">
          <div className="error-message bg-red-500/20 border border-red-400/30 text-red-100 backdrop-blur-sm">
            Error loading tasks: {(fetchError as Error).message}
          </div>
        </div>

        {/* Show ChatInterface even during error */}
        <div className="chat-interface-container mt-lg" style={{ marginTop: '2rem' }}>
          <h2 className="text-xl font-semibold text-white mb-4">AI Assistant</h2>
          <ChatInterface userId={user?.id || ""} />
        </div>
      </div>
    );
  }

  // Controls for search, filter, and sort
  const renderControls = () => (
    <div className="controls-container mb-lg grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
      {/* Search */}
      <div className="search-control">
        <label htmlFor="search" className="form-label mb-sm text-secondary-200">Search</label>
        <input
          id="search"
          type="text"
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          placeholder="Search tasks..."
          className="form-input w-full bg-white/20 border-white/30 text-white placeholder:text-white/60 focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
        />
      </div>

      {/* Priority Filter */}
      <div className="priority-filter">
        <label htmlFor="priorityFilter" className="form-label mb-sm text-secondary-200">Priority</label>
        <select
          id="priorityFilter"
          value={filterPriority}
          onChange={(e) => setFilterPriority(e.target.value)}
          className="form-select w-full bg-white/20 border-white/30 text-white focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
        >
          <option value="all">All Priorities</option>
          <option value="high">High</option>
          <option value="medium">Medium</option>
          <option value="low">Low</option>
        </select>
      </div>

      {/* Status Filter */}
      <div className="status-filter">
        <label htmlFor="statusFilter" className="form-label mb-sm text-secondary-200">Status</label>
        <select
          id="statusFilter"
          value={filterStatus}
          onChange={(e) => setFilterStatus(e.target.value)}
          className="form-select w-full bg-white/20 border-white/30 text-white focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
        >
          <option value="all">All Statuses</option>
          <option value="active">Active</option>
          <option value="completed">Completed</option>
        </select>
      </div>

      {/* Sort */}
      <div className="sort-control">
        <label htmlFor="sortBy" className="form-label mb-sm text-secondary-200">Sort By</label>
        <div className="flex gap-2">
          <select
            id="sortBy"
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value)}
            className="form-select flex-1 bg-white/20 border-white/30 text-white focus:border-primary-300 focus:ring focus:ring-primary-300/50 rounded-lg px-3 py-2"
          >
            <option value="created_at">Date Created</option>
            <option value="title">Title</option>
            <option value="priority">Priority</option>
            <option value="due_at">Due Date</option>
          </select>
          <button
            onClick={() => setSortOrder(sortOrder === "asc" ? "desc" : "asc")}
            className="btn btn-outline bg-white/20 text-white border-white/30 hover:bg-white/30 hover:border-white/40 transition-all duration-300 px-3"
          >
            {sortOrder === "asc" ? "↑" : "↓"}
          </button>
        </div>
      </div>
    </div>
  );

  // Empty state
  if (!filteredAndSortedTasks || filteredAndSortedTasks.length === 0) {
    return (
      <div className="enhanced-task-list-container">
        {renderControls()}
        
        {!showForm && (
          <div className="task-list-empty flex flex-column justify-center align-center text-center">
            <div className="mb-lg">
              <svg xmlns="http://www.w3.org/2000/svg" className="h-16 w-16 text-secondary-300 mx-auto" fill="none" viewBox="0 0 24 24" stroke="currentColor" width="64" height="64">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={1.5} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
              </svg>
            </div>
            <h2 className="mb-md text-white">No tasks found</h2>
            <p className="text-secondary-200 mb-lg">
              {searchTerm || filterPriority !== "all" || filterStatus !== "all" 
                ? "Try adjusting your search or filter criteria" 
                : "Get started by creating your first task"}
            </p>
            <button
              onClick={() => setShowForm(true)}
              className="btn btn-primary task-list-create-btn flex align-center justify-center bg-gradient-to-r from-primary-500 to-primary-600 hover:from-primary-600 hover:to-primary-700 text-white font-semibold shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-0.5"
            >
              <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor" width="20" height="20">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
              </svg>
              Create Task
            </button>
          </div>
        )}

        {showForm && (
          <div className="task-list-form card p-lg bg-white/10 backdrop-blur-lg border border-white/20 shadow-xl">
            {error && (
              <div className="error-message mb-lg bg-red-500/20 border border-red-400/30 text-red-100 backdrop-blur-sm">
                {error}
              </div>
            )}
            <EnhancedTaskForm
              onSubmit={handleCreateTask}
              onCancel={() => setShowForm(false)}
              loading={createMutation.isPending}
            />
          </div>
        )}

        {/* Chat Interface - Always visible */}
        <div className="chat-interface-container mt-lg" style={{ marginTop: '2rem' }}>
          <h2 className="text-xl font-semibold text-white mb-4">AI Assistant</h2>
          <ChatInterface userId={user?.id || ""} />
        </div>
      </div>
    );
  }

  // Task list
  return (
    <div className="enhanced-task-list-container">
      {renderControls()}
      
      <div className="flex justify-between items-center mb-lg">
        {!showForm && (
          <button
            onClick={() => setShowForm(true)}
            className="btn btn-primary task-list-add-btn flex align-center justify-center bg-gradient-to-r from-primary-500 to-primary-600 hover:from-primary-600 hover:to-primary-700 text-white font-semibold shadow-lg hover:shadow-xl transition-all duration-300 transform hover:-translate-y-0.5"
          >
            <svg xmlns="http://www.w3.org/2000/svg" className="h-5 w-5 mr-2" fill="none" viewBox="0 0 24 24" stroke="currentColor" width="20" height="20">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6v6m0 0v6m0-6h6m-6 0H6" />
            </svg>
            Add Task
          </button>
        )}

        {showForm && (
          <div className="task-list-form card p-lg mb-lg bg-white/10 backdrop-blur-lg border border-white/20 shadow-xl flex-grow">
            {error && (
              <div className="error-message mb-lg bg-red-500/20 border border-red-400/30 text-red-100 backdrop-blur-sm">
                {error}
              </div>
            )}
            <EnhancedTaskForm
              onSubmit={handleCreateTask}
              onCancel={() => setShowForm(false)}
              loading={createMutation.isPending}
            />
          </div>
        )}
      </div>

      <div className="task-list-items">
        <p className="text-secondary-300 mb-4">
          Showing {filteredAndSortedTasks.length} of {tasks?.length} tasks
        </p>
        {filteredAndSortedTasks.map((task) => (
          <EnhancedTaskItem key={task.id} task={task} userId={user?.id || ""} />
        ))}
      </div>

      {/* Chat Interface - Always visible */}
      <div className="chat-interface-container mt-lg" style={{ marginTop: '2rem' }}>
        <h2 className="text-xl font-semibold text-white mb-4">AI Assistant</h2>
        <ChatInterface userId={user?.id || ""} />
      </div>
    </div>
  );
}