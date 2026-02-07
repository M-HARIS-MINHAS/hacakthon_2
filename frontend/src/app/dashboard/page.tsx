// frontend/src/app/dashboard/page.tsx
'use client';

import { useState, useEffect } from 'react';
import { useRouter } from 'next/navigation';
import Link from 'next/link';
import TaskList from '../../components/TaskList';
import TaskForm from '../../components/TaskForm';
import ProtectedRoute from '../../components/ProtectedRoute';
import { Task } from '../../lib/types';
import { apiClient } from '../../lib/api';

export default function DashboardPage() {
  const router = useRouter();
  const [loading, setLoading] = useState(true);
  const [tasks, setTasks] = useState<Task[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [filter, setFilter] = useState<'all' | 'completed' | 'pending'>('all');
  const [sort, setSort] = useState<'created' | 'title'>('created');
  const [search, setSearch] = useState<string>('');

  // Load tasks on component mount
  useEffect(() => {
    const token = localStorage.getItem('token');
    if (!token) {
      router.push('/auth/signin');
      return;
    }

    fetchTasks();
  }, [router, filter, sort]);

  const fetchTasks = async () => {
    try {
      setLoading(true);

      const token = localStorage.getItem('token');
      if (!token) {
        router.push('/auth/signin');
        return;
      }

      // Fetch tasks from the API - apiClient handles authentication internally
      const tasksData = await apiClient.getTasks();
      setTasks(tasksData);
    } catch (err) {
      console.error('Error fetching tasks:', err);
      setError('Failed to load tasks. Please try again later.');
    } finally {
      setLoading(false);
    }
  };

  const handleTaskCreated = (newTask: Task) => {
    // Optimistic UI update (T067)
    setTasks([newTask, ...tasks]);
  };

  const handleTaskUpdated = (updatedTask: Task) => {
    // Optimistic UI update (T067) - already handled in TaskCard, but ensure state is updated
    setTasks(tasks.map(task => task.id === updatedTask.id ? updatedTask : task));
  };

  const handleTaskDeleted = (deletedTaskId: number) => {
    setTasks(tasks.filter(task => task.id !== deletedTaskId));
  };

  // Filter, search, and sort tasks
  const filteredAndSortedTasks = tasks
    .filter(task => {
      // Apply status filter
      if (filter === 'completed') return task.completed;
      if (filter === 'pending') return !task.completed;
      return true; // 'all'
    })
    .filter(task => {
      // Apply search filter
      if (!search) return true;
      const searchLower = search.toLowerCase();
      return (
        task.title.toLowerCase().includes(searchLower) ||
        (task.description && task.description.toLowerCase().includes(searchLower))
      );
    })
    .sort((a, b) => {
      // Apply sorting
      if (sort === 'title') {
        return a.title.localeCompare(b.title);
      }
      // Default: sort by created date (newest first)
      return new Date(b.created_at).getTime() - new Date(a.created_at).getTime();
    });

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-gray-50">
        <div className="text-center">
          <h1 className="text-3xl font-bold text-gray-800 mb-4">Loading Dashboard...</h1>
        </div>
      </div>
    );
  }

  return (
    <ProtectedRoute fallbackRoute="/auth/signin">
      <div className="min-h-screen bg-gray-50">
        {/* Navigation Header */}
        <header className="bg-white shadow">
          <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8 flex justify-between items-center">
            <h1 className="text-2xl font-bold text-gray-900">Todo Dashboard</h1>
            <div className="flex items-center space-x-4">
              <button
                onClick={() => {
                  localStorage.removeItem('token');
                  router.push('/auth/signin');
                }}
                className="text-gray-600 hover:text-gray-900"
              >
                Sign Out
              </button>
            </div>
          </div>
        </header>

        <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
          <div className="flex flex-col md:flex-row gap-8">
            {/* Left Column - Task Form */}
            <div className="md:w-1/3">
              <TaskForm onTaskCreated={handleTaskCreated} />
            </div>

            {/* Right Column - Task List */}
            <div className="md:w-2/3">
              <TaskList
                tasks={filteredAndSortedTasks}
                onTaskUpdate={handleTaskUpdated}
                onTaskDelete={handleTaskDeleted}
                loading={loading}
                error={error}
                currentFilter={filter}
                currentSort={sort}
                currentSearch={search}
                onFilterChange={setFilter}
                onSortChange={setSort}
                onSearchChange={setSearch}
              />
            </div>
          </div>
        </main>
      </div>
    </ProtectedRoute>
  );
}