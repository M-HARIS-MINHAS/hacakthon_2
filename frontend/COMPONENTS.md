# Frontend Components Documentation (T099)

This document provides comprehensive documentation for all frontend components in the Todo application.

## Component Overview

The frontend is built with Next.js 16+ and React, using TypeScript for type safety and Tailwind CSS for styling.

## Core Components

### TaskForm

**Location**: `src/components/TaskForm.tsx`

**Purpose**: Form component for creating new tasks.

**Props**:
- `onTaskCreated: (task: Task) => void` - Callback function called when a task is successfully created

**Features**:
- Form validation (title required, 1-200 characters, description optional up to 1000 characters)
- Loading states during task creation
- Error handling with user-friendly notifications
- Responsive design

**Usage**:
```tsx
<TaskForm onTaskCreated={(task) => console.log('Task created:', task)} />
```

### TaskList

**Location**: `src/components/TaskList.tsx`

**Purpose**: Displays a list of tasks with filtering, sorting, and search capabilities.

**Props**:
- `tasks: Task[]` - Array of tasks to display
- `onTaskUpdate: (task: Task) => void` - Callback when a task is updated
- `onTaskDelete: (id: number) => void` - Callback when a task is deleted
- `loading: boolean` - Loading state
- `error?: string | null` - Error message to display
- `currentFilter: 'all' | 'completed' | 'pending'` - Current filter state
- `currentSort: 'created' | 'title'` - Current sort order
- `currentSearch?: string` - Current search query
- `onFilterChange: (filter) => void` - Filter change handler
- `onSortChange: (sort) => void` - Sort change handler
- `onSearchChange: (search: string) => void` - Search change handler

**Features**:
- Filter by completion status (All, Pending, Completed)
- Sort by creation date or title
- Search functionality with debouncing
- Keyboard shortcuts (Alt+1-5 for filters/sorts, Alt+S for search)
- Responsive design
- Accessibility features (ARIA labels, keyboard navigation)

**Usage**:
```tsx
<TaskList
  tasks={tasks}
  onTaskUpdate={handleUpdate}
  onTaskDelete={handleDelete}
  loading={false}
  currentFilter="all"
  currentSort="created"
  onFilterChange={setFilter}
  onSortChange={setSort}
  onSearchChange={setSearch}
/>
```

### TaskCard

**Location**: `src/components/TaskCard.tsx`

**Purpose**: Individual task card component with edit and delete functionality.

**Props**:
- `task: Task` - The task object to display
- `onUpdate: (task: Task) => void` - Callback when task is updated
- `onDelete: (id: number) => void` - Callback when task is deleted

**Features**:
- Inline editing
- Task completion toggle with optimistic UI updates
- Delete confirmation dialog
- Form validation for updates (T065)
- Optimistic UI updates (T067)
- Accessibility features (ARIA labels, semantic HTML)

**Usage**:
```tsx
<TaskCard
  task={task}
  onUpdate={handleUpdate}
  onDelete={handleDelete}
/>
```

### LoginForm

**Location**: `src/components/LoginForm.tsx`

**Purpose**: User authentication login form.

**Features**:
- Email and password input
- Form validation
- Error handling
- Loading states
- Responsive design

### RegistrationForm

**Location**: `src/components/RegistrationForm.tsx`

**Purpose**: User registration form.

**Features**:
- Email and password input with validation
- Password strength requirements
- Error handling
- Loading states
- Responsive design

### Navbar

**Location**: `src/components/Navbar.tsx`

**Purpose**: Navigation bar component.

**Features**:
- Authentication-based navigation links
- User session display
- Logout functionality
- Responsive design

### ProtectedRoute

**Location**: `src/components/ProtectedRoute.tsx`

**Purpose**: Higher-order component for protecting routes that require authentication.

**Props**:
- `fallbackRoute: string` - Route to redirect to if not authenticated
- `children: React.ReactNode` - Child components to render if authenticated

**Usage**:
```tsx
<ProtectedRoute fallbackRoute="/auth/signin">
  <DashboardContent />
</ProtectedRoute>
```

### ConfirmationDialog

**Location**: `src/components/ConfirmationDialog.tsx`

**Purpose**: Reusable confirmation dialog for destructive actions.

**Props**:
- `isOpen: boolean` - Whether the dialog is visible
- `title: string` - Dialog title
- `message: string` - Confirmation message
- `onConfirm: () => void` - Confirm action handler
- `onCancel: () => void` - Cancel action handler
- `confirmText?: string` - Confirm button text (default: "Confirm")
- `cancelText?: string` - Cancel button text (default: "Cancel")

### Notification

**Location**: `src/components/Notification.tsx`

**Purpose**: Toast notification component for user feedback.

**Props**:
- `type: 'success' | 'error'` - Notification type
- `message: string` - Notification message
- `onClose: () => void` - Close handler

### ErrorBoundary

**Location**: `src/components/ErrorBoundary.tsx`

**Purpose**: React error boundary for catching and handling component errors.

## Layout Components

### Dashboard Page

**Location**: `src/app/dashboard/page.tsx`

**Purpose**: Main dashboard page displaying task management interface.

**Features**:
- Task creation form
- Task list with filtering and sorting
- Protected route (requires authentication)
- Responsive layout

### Auth Pages

**Location**: `src/app/auth/signin/page.tsx` and `src/app/auth/signup/page.tsx`

**Purpose**: Authentication pages for user sign-in and sign-up.

## Accessibility Features (T111)

All components include accessibility features:

- **ARIA Labels**: All interactive elements have descriptive `aria-label` attributes
- **Semantic HTML**: Proper use of semantic HTML elements (`<article>`, `<header>`, `<main>`, etc.)
- **Keyboard Navigation**: Full keyboard support with shortcuts
- **Focus Management**: Proper focus indicators and focus management
- **Screen Reader Support**: All content is accessible to screen readers
- **Color Contrast**: Meets WCAG AA contrast requirements

## Responsive Design (T100)

All components are responsive and work across:
- Mobile devices (320px+)
- Tablets (768px+)
- Desktop (1024px+)
- Large screens (1920px+)

Using Tailwind CSS responsive utilities (`sm:`, `md:`, `lg:`, `xl:`).

## State Management

The application uses React hooks for state management:
- `useState` for local component state
- `useEffect` for side effects and data fetching
- Context API (`AuthContext`) for global authentication state

## API Integration

Components communicate with the backend API through the `apiClient` utility located in `src/lib/api.ts`.

## Testing

Component tests are located in `tests/components/` using Jest and React Testing Library.

