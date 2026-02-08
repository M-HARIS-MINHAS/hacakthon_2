# Phase II Web Application with Authentication

This is a todo application that transforms the console app to a web application with multi-user support, persistent database storage, RESTful API design, and responsive frontend UI. The technical approach involves a backend API built with FastAPI and a frontend using Next.js/React, with PostgreSQL as the persistent store. Authentication is implemented using Better Auth with JWT tokens for secure user sessions. The system enforces user isolation so that users can only access their own tasks and data.

## Prerequisites

- Python 3.13+
- Node.js 18+
- PostgreSQL database (or Neon account)
- Better Auth account (optional, can be self-hosted)

- open project:[https://todo-app-amber-ten-88.vercel.app/]

## Setup Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

4. Create a `.env` file and add the following configuration:
   ```env
   DATABASE_URL=your_postgresql_connection_string
   SECRET_KEY=your_32_char_secret_key
   ```

5. Run database migrations:
   ```bash
   alembic upgrade head
   ```

6. Start the backend server:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

## Setup Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env.local` file and add the following configuration:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

4. Start the frontend development server:
   ```bash
   npm run dev
   ```

## Architecture Overview

- **Frontend**: Next.js 16+ with React components, Tailwind CSS, and Better Auth client
- **Backend**: FastAPI with JWT middleware, SQLModel ORM, and PostgreSQL
- **Authentication**: Better Auth with JWT tokens for secure API access
- **Database**: PostgreSQL (cloud-hosted via Neon recommended)

## Key Endpoints

- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login a user
- `GET /api/{user_id}/tasks` - List user's tasks
- `POST /api/{user_id}/tasks` - Create new task
- `GET /api/{user_id}/tasks/{id}` - Get specific task
- `PUT /api/{user_id}/tasks/{id}` - Update task
- `DELETE /api/{user_id}/tasks/{id}` - Delete task
- `PATCH /api/{user_id}/tasks/{id}/complete` - Toggle completion status

All endpoints except auth endpoints require a valid JWT token in the Authorization header.
