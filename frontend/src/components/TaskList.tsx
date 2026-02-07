// frontend/src/components/TaskList.tsx
import React, { useState, useEffect } from 'react';
import TaskCard from './TaskCard';
import { Task } from '../lib/types';

interface TaskListProps {
  tasks: Task[];
  onTaskUpdate: (task: Task) => void;
  onTaskDelete: (id: number) => void;
  loading: boolean;
  error?: string | null;
  currentFilter: 'all' | 'completed' | 'pending';
  currentSort: 'created' | 'title';
  currentSearch?: string;
  onFilterChange: (filter: 'all' | 'completed' | 'pending') => void;
  onSortChange: (sort: 'created' | 'title') => void;
  onSearchChange: (search: string) => void;
}

const TaskList: React.FC<TaskListProps> = ({
  tasks,
  onTaskUpdate,
  onTaskDelete,
  loading,
  error,
  currentFilter,
  currentSort,
  currentSearch = '',
  onFilterChange,
  onSortChange,
  onSearchChange
}) => {
  const [localSearch, setLocalSearch] = useState(currentSearch);

  // Debounce the search input to avoid too many API calls
  useEffect(() => {
    const delayDebounceFn = setTimeout(() => {
      onSearchChange(localSearch);
    }, 300); // 300ms debounce

    return () => clearTimeout(delayDebounceFn);
  }, [localSearch, onSearchChange]);

  // Set up keyboard shortcuts
  useEffect(() => {
    const handleKeyDown = (e: KeyboardEvent) => {
      // Shortcut for focusing search: Alt+S
      if (e.altKey && e.key === 's') {
        const searchInput = document.getElementById('task-search');
        if (searchInput) {
          searchInput.focus();
        }
      }

      // Shortcut for filtering: Alt+F followed by a key
      if (e.altKey && e.key === 'f') {
        // Focus on the filter section - we'll use a ref for this in a moment
        const filterButtons = document.querySelectorAll('[aria-label^="filter-button"]');
        if (filterButtons.length > 0) {
          (filterButtons[0] as HTMLElement).focus();
        }
      }

      // Direct shortcuts for filter options:
      // Alt+1 - Filter by all
      if (e.altKey && e.key === '1') {
        onFilterChange('all');
      }
      // Alt+2 - Filter by pending
      if (e.altKey && e.key === '2') {
        onFilterChange('pending');
      }
      // Alt+3 - Filter by completed
      if (e.altKey && e.key === '3') {
        onFilterChange('completed');
      }

      // Direct shortcuts for sort options:
      // Alt+4 - Sort by date
      if (e.altKey && e.key === '4') {
        onSortChange('created');
      }
      // Alt+5 - Sort by title
      if (e.altKey && e.key === '5') {
        onSortChange('title');
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => {
      window.removeEventListener('keydown', handleKeyDown);
    };
  }, [onFilterChange, onSortChange, onSearchChange]);

  if (loading) {
    return (
      <div className="bg-white shadow rounded-lg p-6">
        <p className="text-gray-500">Loading tasks...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div className="bg-white shadow rounded-lg p-6">
        <p className="text-red-500">Error loading tasks: {error}</p>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4">
        <h2 className="text-xl font-semibold text-gray-800">Your Tasks</h2>

        {/* Search bar */}
        <div className="w-full sm:w-64">
          <div className="relative">
            <input
              id="task-search"
              type="text"
              value={localSearch}
              onChange={(e) => setLocalSearch(e.target.value)}
              placeholder="Search tasks..."
              className="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              aria-label="Search tasks"
            />
            <div className="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
              <svg className="h-5 w-5 text-gray-400" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M8 4a4 4 0 100 8 4 4 0 000-8zM2 8a6 6 0 1110.89 3.476l4.817 4.817a1 1 0 01-1.414 1.414l-4.816-4.816A6 6 0 012 8z" clipRule="evenodd" />
              </svg>
            </div>
          </div>
        </div>

        {/* Filter and sort controls */}
        <div className="flex flex-wrap gap-2">
          {/* Filter buttons with keyboard shortcuts */}
          <div className="flex flex-wrap gap-1 mr-2">
            <button
              onClick={() => onFilterChange('all')}
              aria-label="filter-button-all"
              className={`px-2 py-1 rounded text-xs ${
                currentFilter === 'all'
                  ? 'bg-blue-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              All (Alt+1)
            </button>
            <button
              onClick={() => onFilterChange('pending')}
              aria-label="filter-button-pending"
              className={`px-2 py-1 rounded text-xs ${
                currentFilter === 'pending'
                  ? 'bg-yellow-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              Pending (Alt+2)
            </button>
            <button
              onClick={() => onFilterChange('completed')}
              aria-label="filter-button-completed"
              className={`px-2 py-1 rounded text-xs ${
                currentFilter === 'completed'
                  ? 'bg-green-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              Completed (Alt+3)
            </button>
          </div>

          {/* Sort controls with keyboard shortcuts */}
          <div className="flex flex-wrap gap-1">
            <button
              onClick={() => onSortChange('created')}
              aria-label="sort-button-date"
              className={`px-2 py-1 rounded text-xs ${
                currentSort === 'created'
                  ? 'bg-purple-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              By Date (Alt+4)
            </button>
            <button
              onClick={() => onSortChange('title')}
              aria-label="sort-button-title"
              className={`px-2 py-1 rounded text-xs ${
                currentSort === 'title'
                  ? 'bg-purple-600 text-white'
                  : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
              }`}
            >
              By Title (Alt+5)
            </button>
          </div>
        </div>
      </div>

      {tasks.length === 0 ? (
        <div className="bg-white shadow rounded-lg p-6">
          <p className="text-gray-500">
            {currentSearch
              ? 'No tasks match your search.'
              : currentFilter === 'completed'
                ? 'No completed tasks yet.'
                : currentFilter === 'pending'
                  ? 'No pending tasks yet.'
                  : 'No tasks yet. Create your first task!'}
          </p>
        </div>
      ) : (
        <div className="space-y-3">
          {tasks.map((task) => (
            <TaskCard
              key={task.id}
              task={task}
              onUpdate={onTaskUpdate}
              onDelete={onTaskDelete}
            />
          ))}
        </div>
      )}
    </div>
  );
};

export default TaskList;