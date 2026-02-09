/**
 * Task Type Definitions
 * TypeScript interfaces for task data
 */

export interface Task {
  id: number;
  user_id: string;
  title: string;
  description: string | null;
  status: string; // pending, in_progress, completed
  priority: string; // high, medium, low
  tags: string[] | null;
  due_at: string | null; // ISO date string
  remind_at: string | null; // ISO date string
  is_recurring: boolean;
  recurrence_pattern: string | null; // daily, weekly, monthly
  completed: boolean;
  created_at: string;
  updated_at: string;
  completed_at: string | null;
}

export interface TaskCreate {
  title: string;
  description?: string;
  priority?: string;
  tags?: string[];
  due_at?: string;
  remind_at?: string;
  is_recurring?: boolean;
  recurrence_pattern?: string;
}

export interface TaskUpdate {
  title?: string;
  description?: string;
  status?: string;
  priority?: string;
  tags?: string[];
  due_at?: string;
  remind_at?: string;
  is_recurring?: boolean;
  recurrence_pattern?: string;
}

export interface TaskCompletionToggle {
  completed: boolean;
}
