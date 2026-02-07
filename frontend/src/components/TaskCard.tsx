// frontend/src/components/TaskCard.tsx
import React, { useState } from 'react';
import { Task } from '../lib/types';
import { apiClient } from '../lib/api';
import ConfirmationDialog from './ConfirmationDialog';

interface TaskCardProps {
  task: Task;
  onUpdate: (task: Task) => void;
  onDelete: (id: number) => void;
}

const TaskCard: React.FC<TaskCardProps> = ({ task, onUpdate, onDelete }) => {
  const [isEditing, setIsEditing] = useState(false);
  const [title, setTitle] = useState(task.title);
  const [description, setDescription] = useState(task.description || '');
  const [isUpdating, setIsUpdating] = useState(false);
  const [showDeleteDialog, setShowDeleteDialog] = useState(false);

  const handleToggleComplete = async () => {
    // Optimistic UI update (T067)
    const optimisticTask = { ...task, completed: !task.completed };
    onUpdate(optimisticTask);

    try {
      const token = localStorage.getItem('token');
      if (!token) {
        // Revert on error
        onUpdate(task);
        return;
      }

      const updatedTask = await apiClient.completeTask(task.id.toString());

      onUpdate(updatedTask);
    } catch (error) {
      console.error('Error toggling task completion:', error);
      // Revert optimistic update on error
      onUpdate(task);
      alert('Failed to update task. Please try again.');
    }
  };

  const handleUpdate = async () => {
    // Validation for task update form (T065)
    if (!title.trim()) {
      alert('Title is required');
      return;
    }

    if (title.trim().length < 1 || title.trim().length > 200) {
      alert('Title must be between 1 and 200 characters');
      return;
    }

    if (description && description.length > 1000) {
      alert('Description must be at most 1000 characters');
      return;
    }

    setIsUpdating(true);
    try {
      const token = localStorage.getItem('token');
      if (!token) return;

      const updatedTask = await apiClient.updateTask(
        task.id.toString(),
        { title: title.trim(), description: description.trim() || undefined }
      );

      onUpdate(updatedTask);
      setIsEditing(false);
    } catch (error) {
      console.error('Error updating task:', error);
      alert('Failed to update task. Please try again.');
    } finally {
      setIsUpdating(false);
    }
  };

  const handleDelete = async () => {
    // Optimistic UI update (T067)
    const taskId = task.id;
    onDelete(taskId);

    try {
      const token = localStorage.getItem('token');
      if (!token) {
        // Revert on error - would need to add task back to list
        return;
      }

      await apiClient.deleteTask(task.id.toString());
    } catch (error) {
      console.error('Error deleting task:', error);
      // Revert optimistic update on error - would need to add task back
      alert('Failed to delete task. Please try again.');
    } finally {
      setShowDeleteDialog(false);
    }
  };

  return (
    <div
      className={`bg-white shadow rounded-lg p-4 border-l-4 ${task.completed ? 'border-green-500' : 'border-blue-500'}`}
      role="article"
      aria-label={`Task: ${task.title}`}
    >
      {isEditing ? (
        <div className="space-y-3">
          <div>
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
              minLength={1}
              maxLength={200}
              aria-label="Task title"
            />
            <p className="mt-1 text-xs text-gray-500">1-200 characters</p>
          </div>
          <div>
            <textarea
              value={description}
              onChange={(e) => setDescription(e.target.value)}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              placeholder="Description (optional)"
              maxLength={1000}
              rows={3}
              aria-label="Task description"
            />
            <p className="mt-1 text-xs text-gray-500">Up to 1000 characters</p>
          </div>
          <div className="flex flex-wrap gap-2">
            <button
              onClick={handleUpdate}
              disabled={isUpdating}
              className="px-3 py-1 bg-blue-600 text-white rounded-md hover:bg-blue-700 disabled:opacity-50"
              aria-label="Save task changes"
            >
              {isUpdating ? 'Saving...' : 'Save'}
            </button>
            <button
              onClick={() => {
                setIsEditing(false);
                setTitle(task.title);
                setDescription(task.description || '');
              }}
              className="px-3 py-1 bg-gray-300 text-gray-700 rounded-md hover:bg-gray-400"
              aria-label="Cancel editing task"
            >
              Cancel
            </button>
          </div>
        </div>
      ) : (
        <div>
          <div className="flex flex-col sm:flex-row items-start gap-2">
            <input
              type="checkbox"
              checked={task.completed}
              onChange={handleToggleComplete}
              className="mt-1 h-4 w-4 text-blue-600 rounded focus:ring-blue-500"
              aria-label={`Mark task "${task.title}" as ${task.completed ? 'incomplete' : 'complete'}`}
            />
            <div className="flex-1 min-w-0">
              <h3 className={`text-lg font-medium ${task.completed ? 'line-through text-gray-500' : 'text-gray-900'} break-words`}>
                {task.title}
              </h3>
              {task.description && (
                <p className={`mt-1 text-sm ${task.completed ? 'text-gray-400' : 'text-gray-500'} break-words`}>
                  {task.description}
                </p>
              )}
              <div className="mt-1 text-xs text-gray-400 text-left">
                Created: {new Date(task.created_at).toLocaleString()}
              </div>
            </div>
            <div className="flex flex-wrap gap-2 mt-1 sm:mt-0">
              <button
                onClick={() => setIsEditing(true)}
                className="text-blue-600 hover:text-blue-800 px-2 py-1 text-sm"
                aria-label={`Edit task "${task.title}"`}
              >
                Edit
              </button>
              <button
                onClick={() => setShowDeleteDialog(true)}
                className="text-red-600 hover:text-red-800 px-2 py-1 text-sm"
                aria-label={`Delete task "${task.title}"`}
              >
                Delete
              </button>
            </div>
          </div>
        </div>
      )}

      <ConfirmationDialog
        isOpen={showDeleteDialog}
        title="Delete Task"
        message={`Are you sure you want to delete the task "${task.title}"? This action cannot be undone.`}
        onConfirm={handleDelete}
        onCancel={() => setShowDeleteDialog(false)}
        confirmText="Delete"
        cancelText="Cancel"
      />
    </div>
  );
};

export default TaskCard;