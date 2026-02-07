// frontend/tests/components/TaskList.test.tsx
import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import TaskList from '../../src/components/TaskList';
import { Task } from '../../src/lib/types';

describe('TaskList Component', () => {
  const mockTasks: Task[] = [
    {
      id: 1,
      user_id: 'user1',
      title: 'Completed Task',
      description: 'This is a completed task',
      completed: true,
      created_at: '2023-01-01T00:00:00.000Z',
      updated_at: '2023-01-01T00:00:00.000Z'
    },
    {
      id: 2,
      user_id: 'user1',
      title: 'Pending Task',
      description: 'This is a pending task',
      completed: false,
      created_at: '2023-01-02T00:00:00.000Z',
      updated_at: '2023-01-02T00:00:00.000Z'
    },
    {
      id: 3,
      user_id: 'user1',
      title: 'Another Task',
      description: 'This is another task',
      completed: false,
      created_at: '2023-01-03T00:00:00.000Z',
      updated_at: '2023-01-03T00:00:00.000Z'
    }
  ];

  const mockOnTaskUpdate = jest.fn();
  const mockOnTaskDelete = jest.fn();

  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('displays all tasks when no filter is applied', () => {
    render(
      <TaskList
        tasks={mockTasks}
        onTaskUpdate={mockOnTaskUpdate}
        onTaskDelete={mockOnTaskDelete}
        loading={false}
        error={null}
        currentFilter="all"
        currentSort="created"
        onFilterChange={jest.fn()}
        onSortChange={jest.fn()}
      />
    );

    expect(screen.getAllByText(/Task/)).toHaveLength(3);
  });

  it('filters tasks by completed status', () => {
    render(
      <TaskList
        tasks={mockTasks}
        onTaskUpdate={mockOnTaskUpdate}
        onTaskDelete={mockOnTaskDelete}
        loading={false}
        error={null}
        currentFilter="completed"
        currentSort="created"
        onFilterChange={jest.fn()}
        onSortChange={jest.fn()}
      />
    );

    // Should only show the completed task
    expect(screen.getByText('Completed Task')).toBeInTheDocument();
    expect(screen.queryByText('Pending Task')).not.toBeInTheDocument();
    expect(screen.queryByText('Another Task')).not.toBeInTheDocument();
  });

  it('filters tasks by pending status', () => {
    render(
      <TaskList
        tasks={mockTasks}
        onTaskUpdate={mockOnTaskUpdate}
        onTaskDelete={mockOnTaskDelete}
        loading={false}
        error={null}
        currentFilter="pending"
        currentSort="created"
        onFilterChange={jest.fn()}
        onSortChange={jest.fn()}
      />
    );

    // Should only show the pending tasks
    expect(screen.queryByText('Completed Task')).not.toBeInTheDocument();
    expect(screen.getByText('Pending Task')).toBeInTheDocument();
    expect(screen.getByText('Another Task')).toBeInTheDocument();
  });

  it('displays filter and sort buttons', () => {
    render(
      <TaskList
        tasks={mockTasks}
        onTaskUpdate={mockOnTaskUpdate}
        onTaskDelete={mockOnTaskDelete}
        loading={false}
        error={null}
        currentFilter="all"
        currentSort="created"
        onFilterChange={jest.fn()}
        onSortChange={jest.fn()}
      />
    );

    expect(screen.getByText('All')).toBeInTheDocument();
    expect(screen.getByText('Pending')).toBeInTheDocument();
    expect(screen.getByText('Completed')).toBeInTheDocument();
    expect(screen.getByText('By Date')).toBeInTheDocument();
    expect(screen.getByText('By Title')).toBeInTheDocument();
  });

  it('calls filter change handler when filter buttons are clicked', () => {
    const mockFilterChange = jest.fn();
    
    render(
      <TaskList
        tasks={mockTasks}
        onTaskUpdate={mockOnTaskUpdate}
        onTaskDelete={mockOnTaskDelete}
        loading={false}
        error={null}
        currentFilter="all"
        currentSort="created"
        onFilterChange={mockFilterChange}
        onSortChange={jest.fn()}
      />
    );

    fireEvent.click(screen.getByText('Completed'));
    expect(mockFilterChange).toHaveBeenCalledWith('completed');

    fireEvent.click(screen.getByText('Pending'));
    expect(mockFilterChange).toHaveBeenCalledWith('pending');

    fireEvent.click(screen.getByText('All'));
    expect(mockFilterChange).toHaveBeenCalledWith('all');
  });

  it('calls sort change handler when sort buttons are clicked', () => {
    const mockSortChange = jest.fn();
    
    render(
      <TaskList
        tasks={mockTasks}
        onTaskUpdate={mockOnTaskUpdate}
        onTaskDelete={mockOnTaskDelete}
        loading={false}
        error={null}
        currentFilter="all"
        currentSort="created"
        onFilterChange={jest.fn()}
        onSortChange={mockSortChange}
      />
    );

    fireEvent.click(screen.getByText('By Title'));
    expect(mockSortChange).toHaveBeenCalledWith('title');

    fireEvent.click(screen.getByText('By Date'));
    expect(mockSortChange).toHaveBeenCalledWith('created');
  });
});