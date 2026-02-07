# Data Model for Phase II Web Application with Authentication

## Entities

### User
Represents a system user who can authenticate and manage their own tasks exclusively.

- **user_id**: Unique identifier for the user (string, indexed)
- **email**: User's email address (string, required, unique)
- **password_hash**: Hashed password for authentication (string, required)
- **created_at**: Timestamp when the user account was created (datetime)
- **updated_at**: Timestamp when the user account was last updated (datetime)
- **is_active**: Boolean indicating if the user account is active (boolean, default: True)

### Task
Represents a user's task with title, description, completion status, and timestamps.

- **task_id**: Unique identifier for the task (integer, primary key, auto-increment)
- **user_id**: Foreign key to the user who owns this task (string, indexed, required)
- **title**: Task title (string, 1-200 characters, required)
- **description**: Optional task description (string, up to 1000 characters, optional)
- **completed**: Boolean indicating if the task is completed (boolean, default: False, indexed)
- **created_at**: Timestamp when the task was created (datetime, default: current timestamp)
- **updated_at**: Timestamp when the task was last updated (datetime, default: current timestamp)

### Authentication Session
Represents a user's authenticated state with JWT token verification for API access.

- **session_id**: Unique identifier for the session (string, primary key)
- **user_id**: Foreign key to the user associated with this session (string, required)
- **jwt_token**: The JWT token for the session (string, required)
- **expires_at**: Timestamp when the session expires (datetime, required)
- **created_at**: Timestamp when the session was created (datetime, default: current timestamp)

## Relationships

- **User-Tasks**: One-to-many relationship where one user can have multiple tasks.
  - Foreign key: `user_id` in the `Task` entity references `user_id` in the `User` entity
  - On deletion of a user, all their tasks are automatically deleted (CASCADE)

- **User-Authentication Session**: One-to-many relationship where one user can have multiple active sessions.
  - Foreign key: `user_id` in the `Authentication Session` entity references `user_id` in the `User` entity

## Validation Rules

### Task Validation
- Title must be 1-200 characters
- Description must be 0-1000 characters
- Completed field must be a boolean value
- User_id must reference a valid user

### User Validation
- Email must be a valid email format
- Email must be unique across all users
- Password must be properly hashed (not stored in plain text)

## State Transitions

### Task State Transitions
- **Pending to Completed**: When a user marks a task as complete
- **Completed to Pending**: When a user unmarks a completed task
- **Created**: When a new task is added (initially in pending state)
- **Deleted**: When a user deletes a task (removed from the system)

### User State Transitions
- **Inactive to Active**: When a user account is created
- **Active to Inactive**: When a user account is deactivated or deleted
- **Active to Suspended**: (Optional) If implementing account suspension feature

## Indexes
- User table: Index on user_id for quick lookups
- Task table: Index on user_id for user-specific queries
- Task table: Index on completed for filtering completed tasks
- Session table: Index on expires_at for session cleanup