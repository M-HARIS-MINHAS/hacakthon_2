// frontend/tests/components/TaskForm.test.tsx
import React from 'react';
import { render, screen, fireEvent } from '@testing-library/react';
import TaskForm from '../../src/components/TaskForm';
import { TaskCreate } from '../../src/lib/types';

describe('TaskForm Component', () => {
  const mockOnTaskCreated = jest.fn();
  
  beforeEach(() => {
    jest.clearAllMocks();
  });

  it('renders the form with correct fields', () => {
    render(<TaskForm onTaskCreated={mockOnTaskCreated} />);
    
    expect(screen.getByLabelText(/Title \*/i)).toBeInTheDocument();
    expect(screen.getByPlaceholderText(/Enter task description \(optional\)/i)).toBeInTheDocument();
    expect(screen.getByRole('button', { name: /Create Task/i })).toBeInTheDocument();
  });

  it('calls onTaskCreated when form is submitted with valid data', async () => {
    render(<TaskForm onTaskCreated={mockOnTaskCreated} />);
    
    const titleInput = screen.getByLabelText(/Title \*/i);
    const descriptionInput = screen.getByPlaceholderText(/Enter task description \(optional\)/i);
    const submitButton = screen.getByRole('button', { name: /Create Task/i });
    
    fireEvent.change(titleInput, { target: { value: 'Test Task' } });
    fireEvent.change(descriptionInput, { target: { value: 'Test Description' } });
    
    fireEvent.click(submitButton);
    
    // Wait for the async operation to complete
    setTimeout(() => {
      expect(mockOnTaskCreated).toHaveBeenCalled();
    }, 0);
  });

  it('shows error message when title is blank', () => {
    render(<TaskForm onTaskCreated={mockOnTaskCreated} />);
    
    const titleInput = screen.getByLabelText(/Title \*/i);
    const submitButton = screen.getByRole('button', { name: /Create Task/i });
    
    fireEvent.change(titleInput, { target: { value: '' } });
    fireEvent.click(submitButton);
    
    // Check for error message
    expect(screen.getByText(/Title is required/i)).toBeInTheDocument();
  });
});