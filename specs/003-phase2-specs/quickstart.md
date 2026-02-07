# Quickstart Guide for Phase II Web Application

## Prerequisites

- Python 3.13+
- Node.js 18+
- PostgreSQL database (or Neon account)
- Better Auth account (optional, can be self-hosted)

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

## Database Setup (Neon)

1. Sign up at neon.tech
2. Create a new project
3. Copy the DATABASE_URL from the project page
4. Paste into your backend `.env` file

## Verification

1. Backend health check:
   ```bash
   curl http://localhost:8000/health
   ```

2. Access the frontend at:
   ```
   http://localhost:3000
   ```

3. Test the API with a valid JWT token:
   ```bash
   curl http://localhost:8000/api/testuser/tasks \
     -H "Authorization: Bearer {jwt_token}"
   ```

> Note: Replace `{jwt_token}` with a valid JWT from your authentication system.

## Architecture Overview

- **Frontend**: Next.js 16+ with React components, Tailwind CSS, and Better Auth client
- **Backend**: FastAPI with JWT middleware, SQLModel ORM, and PostgreSQL
- **Authentication**: Better Auth with JWT tokens for secure user sessions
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