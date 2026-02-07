// frontend/src/components/TaskForm.tsx
import React, { useState } from 'react';
import { TaskCreate } from '../lib/types';
import { apiClient } from '../lib/api';
import Notification from './Notification';

interface TaskFormProps {
  onTaskCreated: (task: any) => void; // We'll update this when we have the correct return type
}

const TaskForm: React.FC<TaskFormProps> = ({ onTaskCreated }) => {
  const [title, setTitle] = useState('');
  const [description, setDescription] = useState('');
  const [loading, setLoading] = useState(false);
  const [notification, setNotification] = useState<{ type: 'success' | 'error', message: string } | null>(null);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    if (!title.trim()) {
      setNotification({ type: 'error', message: 'Title is required' });
      return;
    }

    setLoading(true);
    setNotification(null);

    try {
      const token = localStorage.getItem('token');
      if (!token) {
        setNotification({ type: 'error', message: 'Authentication required' });
        return;
      }

      const newTaskData: TaskCreate = {
        title: title.trim(),
        description: description.trim() || undefined
      };

      // Create the task - apiClient handles authentication internally
      const newTask = await apiClient.createTask(newTaskData);

      onTaskCreated(newTask);
      setNotification({ type: 'success', message: 'Task created successfully!' });

      // Reset form
      setTitle('');
      setDescription('');
    } catch (err) {
      setNotification({ type: 'error', message: 'Failed to create task. Please try again.' });
      console.error('Task creation error:', err);
    } finally {
      setLoading(false);
    }
  };

  const closeNotification = () => {
    setNotification(null);
  };

  return (
    <div className="bg-white shadow rounded-lg p-4 sm:p-6">
      <h2 className="text-xl font-semibold text-gray-800 mb-4">Create New Task</h2>

      {notification && (
        <Notification
          type={notification.type}
          message={notification.message}
          onClose={closeNotification}
        />
      )}

      <form onSubmit={handleSubmit}>
        <div className="mb-4">
          <label htmlFor="title" className="block text-sm font-medium text-gray-700 mb-1">
            Title *
          </label>
          <input
            type="text"
            id="title"
            value={title}
            onChange={(e) => setTitle(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            placeholder="Enter task title"
            required
            minLength={1}
            maxLength={200}
          />
          <p className="mt-1 text-xs text-gray-500">1-200 characters</p>
        </div>

        <div className="mb-6">
          <label htmlFor="description" className="block text-sm font-medium text-gray-700 mb-1">
            Description
          </label>
          <textarea
            id="description"
            value={description}
            onChange={(e) => setDescription(e.target.value)}
            className="w-full px-3 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
            placeholder="Enter task description (optional)"
            rows={3}
            maxLength={1000}
          />
          <p className="mt-1 text-xs text-gray-500">Up to 1000 characters</p>
        </div>

        <button
          type="submit"
          disabled={loading}
          className={`w-full py-2 px-4 rounded-md text-white font-medium ${loading ? 'bg-blue-400 cursor-not-allowed' : 'bg-blue-600 hover:bg-blue-700'
            } focus:outline-none focus:ring-2 focus:ring-blue-500 focus:ring-offset-2 transition-colors`}
        >
          {loading ? 'Creating Task...' : 'Create Task'}
        </button>
      </form>
    </div>
  );
};

export default TaskForm;