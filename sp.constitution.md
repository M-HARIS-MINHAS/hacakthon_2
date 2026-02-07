# Constitution: Evolution of Todo - Complete Project
## Hackathon II: Spec-Driven Development (All Phases)

**Project Name:** Evolution of Todo  
**Hackathon:** Hackathon II - Spec-Driven Development  
**Version:** 1.0  
**Date:** December 2025  
**Theme:** From CLI to Distributed Cloud-Native AI Systems  

---

## Executive Summary

The Evolution of Todo is a progressive software development journey that transforms a simple command-line task manager into a sophisticated, AI-powered, cloud-native distributed system. This constitution serves as the foundational specification document for all five phases, establishing the architectural vision, design principles, and evolutionary roadmap.

Each phase builds upon the previous, introducing new technologies, architectural patterns, and capabilities while maintaining backward compatibility with core business logic.

---

## Part 1: Core Principles & Architecture

### 1.1 Guiding Principles

#### Spec-Driven Development
- All features specified in Markdown before implementation
- Claude Code generates implementation from specs (no manual coding)
- Specs are the single source of truth
- Iterative refinement: spec → implementation → test → refine

#### Architecture Evolution
- Each phase introduces new architectural patterns
- Previous functionality preserved and enhanced
- Separation of concerns maintained across all layers
- Progressive complexity aligned with learning objectives

#### Cloud-Native Mindset
- Stateless services by design
- Event-driven architecture (Phase V)
- Containerization ready from Phase I
- Kubernetes-native from Phase IV onwards

#### User-Centric Development
- Clear, intuitive interfaces (CLI → Web → AI)
- Helpful feedback and error messages
- Progressive feature discovery
- Accessibility considerations throughout

### 1.2 Evolution Architecture

```
Phase I           Phase II          Phase III         Phase IV           Phase V
────────          ────────          ─────────         ────────           ────────
Console CLI       Full-Stack        AI Chatbot        Local K8s          Cloud K8s
(Single User)     Web App           (Natural Lang)    (Minikube)         (Production)
│                 │                 │                 │                  │
├─ In-Memory      ├─ API Layer      ├─ MCP Tools     ├─ Docker          ├─ DOKS
├─ Python         ├─ FastAPI        ├─ Agents SDK    ├─ Helm            ├─ Kafka
├─ Task CRUD      ├─ Next.js        ├─ ChatKit       ├─ kubectl-ai      ├─ Dapr
├─ Type-Safe      ├─ SQLModel       ├─ Stateless     ├─ kagent          ├─ Event-Driven
└─ Clean Code     ├─ Neon DB        └─ DB Persisted  ├─ Multi-replica   ├─ Advanced Features
                  ├─ Better Auth                      └─ Local Deploy    └─ Production Ready
                  └─ REST API
```

### 1.3 Data Model Evolution

**Phase I-II: Core Task Model**
```
Task
├── id (integer, auto-incremented)
├── user_id (string, from Phase II)
├── title (string, 1-200 chars)
├── description (string, 0-1000 chars)
├── completed (boolean)
├── created_at (datetime)
└── updated_at (datetime)
```

**Phase III: Add Conversation Model**
```
Conversation
├── id (integer)
├── user_id (string)
├── created_at (datetime)
└── updated_at (datetime)

Message
├── id (integer)
├── conversation_id (foreign key)
├── user_id (string)
├── role (user/assistant)
├── content (text)
└── created_at (datetime)
```

**Phase V: Add Advanced Features**
```
Task (enhanced)
├── priority (high/medium/low)
├── due_date (datetime, nullable)
├── tags (array of strings)
├── recurring (boolean)
├── recurring_pattern (string: daily/weekly/etc)
├── parent_task_id (for recurring)
└── metadata (JSON for extensibility)

Reminder
├── id (integer)
├── task_id (foreign key)
├── user_id (string)
├── remind_at (datetime)
├── notified (boolean)
└── created_at (datetime)
```

---

## Part 2: Phase-by-Phase Specifications

---

## PHASE I: In-Memory Python Console App
**Duration:** Dec 1 - Dec 7, 2025  
**Points:** 100  
**Technology:** Python 3.13+, Claude Code, Spec-Kit Plus

### I.1 Scope & Features

**Required Features (5):**
1. Add Task - Create new todo items
2. Delete Task - Remove tasks by ID
3. Update Task - Modify title/description
4. View Task List - Display all tasks
5. Mark as Complete - Toggle completion status

**Optional Advanced Features:**
- Task search functionality
- Filtering by status
- Task sorting (by date, alphabetically)
- Persistent data export (JSON)

### I.2 Architecture

```
┌─────────────────────────────────────┐
│      CLI Interface Layer            │
│   (User input/output, menu)         │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Application Service Layer         │
│   (TaskService - business logic)    │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│    Data Model Layer                 │
│    (Task dataclass)                 │
└──────────────┬──────────────────────┘
               │
┌──────────────▼──────────────────────┐
│   Repository/Memory Layer           │
│   (TaskRepository - in-memory store)│
└─────────────────────────────────────┘
```

### I.3 Project Structure

```
todo-hackathon/
├── specs/
│   ├── constitution.md           # This file
│   ├── phase1/
│   │   ├── overview.md
│   │   ├── task-model.md
│   │   ├── features/
│   │   │   ├── add-task.md
│   │   │   ├── delete-task.md
│   │   │   ├── update-task.md
│   │   │   ├── view-tasks.md
│   │   │   └── mark-complete.md
│   │   └── api/
│   │       └── cli-commands.md
│   ├── phase2/
│   ├── phase3/
│   ├── phase4/
│   └── phase5/
├── src/
│   ├── __init__.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── repository/
│   │   ├── __init__.py
│   │   └── task_repository.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py
│   ├── cli/
│   │   ├── __init__.py
│   │   └── console.py
│   └── main.py
├── CLAUDE.md                        # Claude Code instructions
├── Constitution.md                  # Full project constitution
├── README.md                        # Setup instructions
├── pyproject.toml                   # UV project config
└── .gitignore
```

### I.4 Key Requirements

- **Type Safety:** Full type hints throughout
- **Clean Code:** SRP, DI, no code duplication
- **Testing:** Unit tests for business logic
- **Documentation:** Docstrings and README
- **Error Handling:** Graceful errors with user guidance
- **User Feedback:** Confirmations for mutations

---

## PHASE II: Full-Stack Web Application
**Duration:** Dec 8 - Dec 14, 2025  
**Points:** 150  
**Technology:** Next.js 16+, FastAPI, SQLModel, Neon PostgreSQL, Better Auth

### II.1 Scope & Features

**Carry Forward:**
- All Phase I features (as API endpoints)
- Core business logic (via service layer)

**New Features:**
1. Multi-user support with authentication
2. REST API endpoints
3. Responsive web frontend
4. Persistent database storage
5. User isolation (JWT token based)

**Optional Features:**
- Task priorities and categories
- Search and filter functionality
- Due dates display
- Task sorting

### II.2 Architecture

```
┌─────────────────────────────────────────────────┐
│           Frontend (Next.js)                    │
│  ┌────────────────────────────────────────────┐ │
│  │ Pages: Dashboard, Tasks, Profile           │ │
│  │ Components: TaskCard, TaskForm, etc        │ │
│  │ API Client: @/lib/api with JWT handling   │ │
│  └────────────────────────────────────────────┘ │
└────────────┬─────────────────────────────────┬──┘
             │ HTTP/JWT                        │
             │                                 │
┌────────────▼───────────────────────────┐     │
│       Backend API (FastAPI)             │     │
│  ┌──────────────────────────────────┐   │     │
│  │ Routes: /api/{user_id}/tasks    │   │     │
│  │ JWT Middleware & Auth            │   │     │
│  │ Service Layer (TaskService)      │   │     │
│  │ SQLModel ORM                     │   │     │
│  └──────────────────────────────────┘   │     │
└────────────┬────────────────────────────┘     │
             │ SQL                              │
             │                                  │
        ┌────▼─────────────────────────────┐   │
        │   Neon PostgreSQL (Cloud)        │   │
        │  - users (Better Auth)           │   │
        │  - tasks                         │   │
        │  - sessions                      │   │
        └─────────────────────────────────┘    │
```

### II.3 Authentication Flow

**Better Auth + JWT Integration:**
1. User signs up/in on frontend → Better Auth creates session + JWT
2. Frontend stores JWT in secure cookie/memory
3. Every API request includes `Authorization: Bearer <token>` header
4. FastAPI middleware verifies JWT signature
5. Backend extracts user_id from token
6. All queries filtered by authenticated user_id

**Security:**
- Shared BETTER_AUTH_SECRET between frontend and backend
- JWT tokens expire automatically (configurable)
- User isolation enforced at database query level
- No cross-user data access possible

### II.4 API Endpoints

```
Authentication (Better Auth handles)
  POST   /auth/signup
  POST   /auth/signin
  POST   /auth/signout
  GET    /auth/session

Tasks (Requires JWT token)
  GET    /api/{user_id}/tasks              [List all]
  POST   /api/{user_id}/tasks              [Create]
  GET    /api/{user_id}/tasks/{id}         [Get one]
  PUT    /api/{user_id}/tasks/{id}         [Update]
  DELETE /api/{user_id}/tasks/{id}         [Delete]
  PATCH  /api/{user_id}/tasks/{id}/complete [Toggle]

Query Parameters
  ?status=pending|completed|all
  ?sort=created|title|due_date
  ?search=keyword
```

### II.5 Monorepo Structure

```
hackathon-todo/
├── .spec-kit/
│   └── config.yaml
├── specs/
│   ├── overview.md
│   ├── architecture.md
│   ├── features/
│   ├── api/
│   ├── database/
│   └── ui/
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── page.tsx
│   │   │   ├── dashboard/
│   │   │   └── layout.tsx
│   │   ├── components/
│   │   ├── lib/
│   │   │   ├── api.ts
│   │   │   └── auth.ts
│   │   └── styles/
│   ├── CLAUDE.md
│   └── package.json
├── backend/
│   ├── src/
│   │   ├── main.py
│   │   ├── models/
│   │   ├── routes/
│   │   ├── services/
│   │   └── db.py
│   ├── CLAUDE.md
│   └── pyproject.toml
├── CLAUDE.md
├── docker-compose.yml
└── README.md
```

### II.6 Key Requirements

- **JWT Security:** Implement proper token validation
- **User Isolation:** Database queries filtered by authenticated user
- **API Design:** RESTful conventions
- **Frontend:** Responsive, accessible UI
- **Error Handling:** Proper HTTP status codes and error responses
- **Documentation:** API documentation (OpenAPI/Swagger)

---

## PHASE III: AI-Powered Todo Chatbot
**Duration:** Dec 15 - Dec 21, 2025  
**Points:** 200  
**Technology:** OpenAI ChatKit, Agents SDK, MCP SDK, SQLModel, Neon

### III.1 Scope & Features

**Carry Forward:**
- All Phase II features (API, database, auth)
- Multi-user support
- Task CRUD operations

**New Features:**
1. Natural language interface (ChatKit UI)
2. AI agent with MCP tools
3. Conversational task management
4. Stateless chat endpoint
5. Conversation history persistence

### III.2 Natural Language Commands

```
User Input                          Agent Action
──────────────────────────────────  ──────────────────────────────
"Add a task to buy groceries"      → add_task(title="Buy groceries")
"Show me all my tasks"             → list_tasks(status="all")
"What's pending?"                  → list_tasks(status="pending")
"Mark task 3 as complete"          → complete_task(task_id=3)
"Delete the meeting task"          → list_tasks() then delete_task()
"Change task 1 to call mom"        → update_task(task_id=1, title="Call mom")
"I need to remember to pay bills"  → add_task(title="Pay bills")
```

### III.3 Architecture

```
┌─────────────────┐
│   ChatKit UI    │
│   (Frontend)    │
└────────┬────────┘
         │ HTTP/JSON
         │
┌────────▼─────────────────────────────────────┐
│      FastAPI Chat Endpoint                   │
│  POST /api/{user_id}/chat                    │
└────────┬─────────────────────────────────────┘
         │
┌────────▼─────────────────────────────────────┐
│    OpenAI Agents SDK                         │
│  - Agent instance                           │
│  - Runner with tools                        │
│  - Message management                       │
└────────┬─────────────────────────────────────┘
         │
┌────────▼─────────────────────────────────────┐
│        MCP Server (Local)                    │
│  - add_task                                  │
│  - list_tasks                                │
│  - complete_task                             │
│  - delete_task                               │
│  - update_task                               │
└────────┬─────────────────────────────────────┘
         │
┌────────▼──────────────────┐
│    Neon PostgreSQL        │
│  - tasks                  │
│  - conversations          │
│  - messages               │
└───────────────────────────┘
```

### III.4 Stateless Request Cycle

```
1. Receive POST /api/{user_id}/chat
   {
     "conversation_id": 123,
     "message": "Add milk to my list"
   }

2. Fetch conversation history from DB
   SELECT * FROM messages 
   WHERE conversation_id = 123
   ORDER BY created_at

3. Build messages array [history + new message]

4. Store user message in DB

5. Run Agent with MCP tools
   agent.run_sync(messages, tools=[mcp_tools])

6. Agent evaluates: Should call add_task()
   MCP tool invokes: add_task(
     user_id="abc123",
     title="Milk"
   )

7. Store assistant response in DB

8. Return to client
   {
     "conversation_id": 123,
     "response": "Added 'Milk' to your tasks!",
     "tool_calls": ["add_task"]
   }

9. Server state = NONE (ready for next request)
```

### III.5 MCP Tools Specification

**Tool: add_task**
```
Purpose: Create new task
Input: {user_id, title, description?}
Output: {task_id, status: "created", title}
```

**Tool: list_tasks**
```
Purpose: Retrieve tasks
Input: {user_id, status?:"all"|"pending"|"completed"}
Output: [{id, title, completed, created_at}, ...]
```

**Tool: complete_task**
```
Purpose: Mark task complete
Input: {user_id, task_id}
Output: {task_id, status: "completed", title}
```

**Tool: delete_task**
```
Purpose: Remove task
Input: {user_id, task_id}
Output: {task_id, status: "deleted", title}
```

**Tool: update_task**
```
Purpose: Modify task
Input: {user_id, task_id, title?, description?}
Output: {task_id, status: "updated", title}
```

### III.6 Key Requirements

- **Stateless Server:** No in-memory state between requests
- **MCP Tools:** Standardized interface for agent interactions
- **Conversation Persistence:** Full history stored in DB
- **Error Handling:** Graceful tool failures with fallback responses
- **Natural Language:** Agent understands context and intent
- **Confirmation:** Every action confirmed to user

---

## PHASE IV: Local Kubernetes Deployment
**Duration:** Dec 22, 2025 - Jan 4, 2026  
**Points:** 250  
**Technology:** Docker, Minikube, Helm, kubectl-ai, kagent, Gordon

### IV.1 Scope & Requirements

**Carry Forward:**
- All Phase III features and functionality
- Complete AI chatbot

**New Features:**
1. Containerization (Docker)
2. Local Kubernetes deployment (Minikube)
3. Helm Charts for orchestration
4. AI-assisted DevOps (kubectl-ai, kagent, Gordon)
5. Multi-replica deployment
6. Local cluster networking

### IV.2 Containerization

**Docker Images Required:**
```
frontend:latest
  - Build: Next.js app
  - Base: node:20-alpine
  - Port: 3000

backend:latest
  - Build: FastAPI app
  - Base: python:3.13-slim
  - Port: 8000

services:
  - Neon PostgreSQL (external cloud)
  - Redis (optional, for caching)
```

### IV.3 Kubernetes Deployment

**Helm Chart Structure:**
```
helm/todo-app/
├── Chart.yaml
├── values.yaml
├── templates/
│   ├── frontend-deployment.yaml
│   ├── backend-deployment.yaml
│   ├── services/
│   ├── configmaps.yaml
│   ├── secrets.yaml
│   └── ingress.yaml
```

**Minikube Deployment:**
```
1. Start Minikube
   minikube start --driver=docker

2. Deploy with Helm
   helm install todo-app ./helm/todo-app

3. Verify
   kubectl get pods
   kubectl get services

4. Access
   minikube service frontend
   minikube service backend
```

### IV.4 AI DevOps Tools

**Gordon (Docker AI Agent):**
```
# Build images intelligently
docker ai "Build frontend and backend images for production"

# Optimize Dockerfile
docker ai "Optimize this Dockerfile for faster builds"

# Troubleshoot
docker ai "Why is the container failing to start?"
```

**kubectl-ai:**
```
# Deploy with intelligence
kubectl-ai "Deploy the todo app with 3 frontend replicas"

# Scale automatically
kubectl-ai "Scale backend to handle 100 concurrent users"

# Diagnose
kubectl-ai "Why are pods in CrashLoopBackOff?"
```

**kagent:**
```
# Cluster analysis
kagent "Analyze cluster health and resource usage"

# Optimization
kagent "Optimize pod resource allocation"

# Monitoring
kagent "Set up health checks for all services"
```

### IV.5 Architecture

```
┌─────────────────────────────────────────────────────┐
│          MINIKUBE KUBERNETES CLUSTER                │
│                                                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐ │
│  │  Frontend   │  │  Frontend   │  │  Frontend   │ │
│  │  Pod (3x)   │  │  Pod        │  │  Pod        │ │
│  └──────┬──────┘  └──────┬──────┘  └──────┬──────┘ │
│         │                │                │        │
│         └────────────┬───┴────────────┬──┘         │
│                      │                │            │
│              ┌───────▼──────┐  ┌─────▼────────┐    │
│              │ Frontend     │  │ Backend      │    │
│              │ Service      │  │ Service      │    │
│              │ (LoadBal)    │  │ (Cluster IP) │    │
│              └───────┬──────┘  └─────┬────────┘    │
│                      │                │            │
│              ┌───────▼──────────────┐ │            │
│              │   Ingress/Proxy      │ │            │
│              │                      │◄─┘            │
│              └───────┬──────────────┘               │
│                      │                              │
│                  ┌───▼────┐                        │
│                  │ :3000   │                        │
│                  └─────────┘                        │
│                                                     │
│  Backend Pods:                                      │
│  ┌──────────────┐  ┌──────────────┐                │
│  │  Backend Pod │  │  Backend Pod │                │
│  │  FastAPI+MCP │  │  FastAPI+MCP │                │
│  └──────┬───────┘  └──────┬───────┘                │
│         │                 │                         │
│         └────────┬────────┘                         │
│                  │                                  │
│                  ▼                                  │
│        (Neon PostgreSQL - External)                │
│        (Redpanda Cloud - External)                 │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### IV.6 Key Requirements

- **Containerization:** Production-ready Docker images
- **Orchestration:** Helm charts deployable to K8s
- **Networking:** Internal service discovery configured
- **Scaling:** Multi-replica deployments
- **Health Checks:** Liveness and readiness probes
- **Resource Limits:** CPU/memory constraints set
- **Logging:** Container logs accessible via kubectl
- **Local Testing:** Full stack runnable on Minikube

---

## PHASE V: Advanced Cloud Deployment
**Duration:** Jan 5 - Jan 18, 2026  
**Points:** 300 + Bonus  
**Technology:** Kafka/Redpanda, Dapr, DigitalOcean DOKS, CI/CD

### V.1 Scope & Requirements

**Carry Forward:**
- All Phase IV functionality and deployment setup
- Kubernetes orchestration

**New Features - Part A: Advanced Features**
1. Recurring tasks (auto-reschedule)
2. Due dates & time reminders
3. Task priorities (high/medium/low)
4. Tags/categories
5. Search & filter
6. Task sorting

**New Features - Part B: Event-Driven Architecture**
1. Kafka/Redpanda for event streaming
2. Dapr for distributed runtime
3. Notification service
4. Recurring task engine
5. Audit log service
6. Real-time sync service

**New Features - Part C: Cloud Deployment**
1. Deploy to DigitalOcean Kubernetes (DOKS)
2. Production-grade infrastructure
3. CI/CD pipeline (GitHub Actions)
4. Monitoring and logging
5. Zero-downtime deployments

### V.2 Advanced Feature Specifications

**Recurring Tasks:**
```
Task Model Enhancement:
├── recurring: boolean
├── recurring_pattern: "daily"|"weekly"|"monthly"|"yearly"
├── recurring_end_date: datetime (optional)
└── parent_task_id: integer (reference)

Flow:
1. Create task with recurring="weekly"
2. Task executes normally
3. On completion, Kafka event published
4. Recurring Task Service consumes event
5. New task auto-created for next week
```

**Due Dates & Reminders:**
```
Task Model:
├── due_date: datetime
├── due_time: time
└── reminder_minutes: integer (15, 30, 60, 1440)

Reminder Model:
├── task_id: FK
├── scheduled_at: datetime
├── sent_at: datetime (null until sent)
└── channel: "push"|"email"|"in-app"

Flow:
1. Task created with due_date + reminder
2. Reminder event published to Kafka
3. Notification Service triggers on schedule
4. Push/email sent to user device
```

**Task Priorities & Tags:**
```
Task Model:
├── priority: "low"|"medium"|"high"
├── tags: string[] (work, home, urgent, etc)
└── category: string

API Filters:
GET /api/tasks?priority=high&tags=work&sort=due_date
```

### V.3 Event-Driven Architecture

**Kafka Topics & Services:**

```
Topic: task-events
├── Event Types: created, updated, completed, deleted
├── Producer: Chat API (MCP Tools)
├── Consumers:
│   ├── Recurring Task Service
│   ├── Audit Log Service
│   └── WebSocket Broadcast Service

Topic: reminders
├── Event Type: reminder_scheduled
├── Producer: Chat API (task creation with due_date)
├── Consumer: Notification Service

Topic: task-updates
├── Event Type: task_changed
├── Producer: Chat API
├── Consumer: WebSocket Service (real-time client sync)
```

**Dapr Building Blocks:**

```
Pub/Sub (Kafka abstraction)
├── Replaces direct kafka-python usage
├── Simplified publish/subscribe
└── Provider swappable via config

State Management (PostgreSQL)
├── Conversation state storage
├── User preferences
└── Temporary processing state

Service Invocation
├── Frontend → Backend communication
├── Built-in retries, circuit breakers
└── Automatic service discovery

Input Bindings (Cron)
├── Scheduled reminder checks
├── Recurring task generation
└── Cleanup jobs

Secrets Management (Kubernetes)
├── API keys secure storage
├── Database credentials
└── JWT signing keys
```

### V.4 Microservices Architecture

```
┌──────────────────────────────────────────────────────────┐
│        DIGITALOCEAN KUBERNETES CLUSTER (DOKS)            │
│                                                          │
│  ┌──────────────────┐  ┌──────────────────┐              │
│  │  Frontend Service│  │  Chat API Service│              │
│  │  (Next.js)       │  │  (FastAPI+MCP)   │              │
│  └────────┬─────────┘  └────────┬─────────┘              │
│           │                     │                        │
│           └──────────┬──────────┘                        │
│                      │                                   │
│              ┌───────▼─────────┐                         │
│              │    Dapr Sidecars│                         │
│              │  - Pub/Sub      │                         │
│              │  - State        │                         │
│              │  - Bindings     │                         │
│              │  - Secrets      │                         │
│              └───────┬─────────┘                         │
│                      │                                   │
│         ┌────────────┼────────────┬──────────────────┐   │
│         │            │            │                  │   │
│    ┌────▼────┐  ┌────▼────┐  ┌───▼──────┐  ┌────────▼─┐ │
│    │Recurring│  │Notif    │  │Audit     │  │WebSocket │ │
│    │Task Svc │  │Service  │  │Service   │  │Service   │ │
│    └─────────┘  └─────────┘  └──────────┘  └──────────┘ │
│                                                          │
└──────────────────────────────────────────────────────────┘
                      │
        ┌─────────────┼──────────────┐
        │             │              │
    ┌───▼──┐    ┌────▼────┐   ┌────▼────┐
    │Neon  │    │Redpanda │   │Monitoring
    │DB    │    │Kafka    │   │(Grafana)
    └──────┘    └─────────┘   └─────────┘
      (AWS)     (Redpanda     (DigitalOcean)
                 Cloud)
```

### V.5 CI/CD Pipeline (GitHub Actions)

```yaml
Workflow: Deploy to DOKS
├── Trigger: Push to main
├── Jobs:
│   ├── Test & Build
│   │   ├── Run tests
│   │   ├── Build Docker images
│   │   └── Push to registry
│   │
│   ├── Deploy Staging
│   │   ├── Update Helm values
│   │   ├── Deploy to staging K8s
│   │   └── Smoke tests
│   │
│   ├── Manual Approval
│   │   └── Wait for approval
│   │
│   └── Deploy Production
│       ├── Blue-green deployment
│       ├── Health checks
│       └── Notify on Slack
```

### V.6 Monitoring & Logging

```
Logging Stack:
├── Application Logs (stdout/stderr)
├── Log Aggregation (ELK or DigitalOcean Logs)
├── Structured Logging (JSON format)
└── Log Retention: 30 days

Monitoring Stack:
├── Prometheus (metrics collection)
├── Grafana (dashboards)
├── Alerts:
│   ├── Pod restarts > 3 in 5 min
│   ├── Service latency > 500ms
│   ├── Error rate > 1%
│   └── Database connection failures
└── Health Checks: Liveness, readiness probes

Key Metrics:
├── Request latency (p50, p95, p99)
├── Request rate (RPS)
├── Error rate by endpoint
├── Task throughput
├── Conversation count
└── MCP tool invocation frequency
```

### V.7 Key Requirements

- **Event-Driven Design:** Decoupled microservices via Kafka
- **Dapr Integration:** All components use Dapr building blocks
- **Production Ready:** DigitalOcean DOKS fully operational
- **Monitoring:** Complete observability stack
- **CI/CD:** Automated deployments to production
- **High Availability:** Multiple replicas, auto-scaling
- **Data Consistency:** Transactional guarantees where needed
- **Disaster Recovery:** Backup and restoration procedures

---

## Part 3: Cross-Phase Requirements

### 3.1 Code Quality Standards

**Type Safety:**
- Python: Full type hints with mypy validation
- TypeScript: Strict mode enabled
- No `any` types without documented reason

**Testing:**
- Phase I: Unit tests for services (>80% coverage)
- Phase II: Unit + integration tests (>70% coverage)
- Phase III: Component tests for MCP tools
- Phase IV: Deployment tests
- Phase V: End-to-end distributed system tests

**Documentation:**
- Docstrings: Google style format
- README: Setup, run, deploy instructions
- API Docs: OpenAPI/Swagger specs
- Architecture: Diagram + text explanation
- Deployment: Step-by-step guides

**Error Handling:**
- All functions handle errors gracefully
- User-friendly error messages
- Logging at appropriate levels (DEBUG, INFO, WARNING, ERROR)
- No silent failures

### 3.2 Database Migrations

**Phase I:** N/A (in-memory)

**Phase II+:**
- Use Alembic for Python/FastAPI migrations
- Version control all schema changes
- Maintain backward compatibility
- Document schema evolution
- Test migration paths

### 3.3 Security Requirements

**Authentication & Authorization:**
- Phase I: N/A
- Phase II+: JWT tokens, secure storage
- Phase III+: MCP tool access control
- Phase IV+: Kubernetes RBAC, network policies
- Phase V+: mTLS between services

**Data Protection:**
- All passwords hashed (bcrypt)
- Sensitive data encrypted at rest
- TLS in transit
- Environment variables for secrets
- Kubernetes secrets for Phase IV+

**API Security:**
- Rate limiting on endpoints
- CORS configured properly
- Input validation on all endpoints
- SQL injection prevention (use ORM)
- No sensitive data in logs

### 3.4 Performance Requirements

| Phase | Requirement |
|-------|------------|
| I | Response time <100ms for all operations |
| II | API latency <200ms (p95) |
| III | Chat response <2 seconds (including MCP calls) |
| IV | 99.9% uptime on local K8s |
| V | 99.95% uptime on DOKS, <1s response time |

### 3.5 Scalability Roadmap

| Aspect | Phase I | Phase II | Phase III | Phase IV | Phase V |
|--------|---------|----------|-----------|----------|---------|
| Users | 1 | 10s | 100s | 1,000s | 10,000s+ |
| Tasks | 1,000s | 10,000s | 100,000s | 1M+ | 10M+ |
| Concurrent | 1 | 10 | 50 | 500 | 5,000+ |
| Database | In-Memory | Single Pod | Single Pod | Replicated | Managed Cloud |
| Deployment | Local | Local/Vercel | Local/Cloud | Minikube | Production DOKS |

### 3.6 Development Workflow

**Spec-Driven Process (All Phases):**
```
1. Read/Write Spec (@specs/feature.md)
   ├── User stories
   ├── Acceptance criteria
   └── Examples

2. Reference in Claude Code
   ├── "Implement @specs/features/add-task.md"
   ├── Claude reads context
   └── Generates code

3. Test & Validate
   ├── Run tests
   ├── Manual testing
   └── Verify acceptance criteria

4. Iterate
   ├── Refine spec if needed
   ├── Ask Claude Code for changes
   └── Repeat until complete
```

**Version Control:**
- Commits follow: `[Phase N] Feature: description`
- Specs updated before implementation
- Separate commits for specs and code
- Git history tells development story

---

## Part 4: Submission & Evaluation

### 4.1 Submission Checklist

**For Each Phase:**
- [ ] Public GitHub repository with all code
- [ ] `/specs` folder with all specifications
- [ ] `CLAUDE.md` files (root + per-layer)
- [ ] `README.md` with setup instructions
- [ ] Working application demonstrating features
- [ ] Demo video (<90 seconds)
- [ ] All tests passing

**Phase-Specific:**
- [ ] Phase I: Console app executable
- [ ] Phase II: Deployed on Vercel + API running
- [ ] Phase III: Chatbot responding to natural language
- [ ] Phase IV: Running on Minikube locally
- [ ] Phase V: Deployed on DigitalOcean DOKS

### 4.2 Evaluation Criteria

**Code Quality (30%)**
- Type safety and error handling
- Clean architecture and separation of concerns
- Test coverage and quality
- Documentation completeness

**Feature Completeness (30%)**
- All required features implemented
- Acceptance criteria met
- Bonus features (if claimed)
- Bug-free operation

**Spec-Driven Development (20%)**
- Specs written before implementation
- Specs accurately describe functionality
- Claude Code used effectively
- Iterative refinement demonstrated

**Deployment & Operations (20%)**
- Phase IV: Kubernetes deployment working
- Phase V: Cloud deployment operational
- Monitoring and logging configured
- CI/CD pipeline functioning

### 4.3 Scoring

| Phase | Base Points | Completion | Notes |
|-------|------------|-----------|-------|
| I | 100 | All 5 features | Console app |
| II | 150 | Basic + Auth | Web app |
| III | 200 | Chatbot fully functional | MCP integration |
| IV | 250 | Minikube deployed | Local K8s |
| V | 300 | DOKS + Kafka + Dapr | Production |
| **Total** | **1,000** | | |

**Bonus Points** (up to +600):
- Reusable Intelligence (Subagents) +200
- Cloud-Native Blueprints +200
- Multi-language Support (Urdu) +100
- Voice Commands +200

---

## Part 5: Key Principles Summary

### Core Philosophy

```
Spec-Driven Development → Cloud-Native Mindset
       ↓                          ↓
   Clear Intent         Distributed Systems
   Type Safety          Event-Driven
   Clean Code           Scalable
   AI Assistance        Production Ready
```

### Architecture Evolution Path

```
Phase I: Understand fundamentals
  └─ Single-user, in-memory, CLI

Phase II: Add complexity gradually
  └─ Multi-user, persistent, web UI

Phase III: Introduce intelligence
  └─ Natural language, AI agents, MCP

Phase IV: Learn containerization
  └─ Docker, orchestration, local K8s

Phase V: Master production systems
  └─ Event-driven, distributed, cloud-native
```

### Success Metrics

✅ **All phases completed on time**  
✅ **Code quality scores >85%**  
✅ **Specs written first, code generated second**  
✅ **Features working as specified**  
✅ **Deployment pipeline operational**  
✅ **Team collaboration (if applicable)**  

---

## Conclusion

The Evolution of Todo is more than a hackathon project—it's a comprehensive journey through modern software development. By following this constitution and maintaining spec-driven discipline, participants will gain deep understanding of:

- Clean code architecture and design patterns
- AI-assisted development workflows
- Full-stack web application development
- Cloud-native and distributed systems
- Infrastructure as code and DevOps practices

This foundation prepares participants to become architects of intelligent systems and potentially founding members of the Panaversity ecosystem.

**Remember:** The specs are your guide. Claude Code is your assistant. Iteration is your path to excellence.

---

**Document Information**
- **Version:** 1.0
- **Last Updated:** December 2025
- **Hackathon:** Hackathon II: Spec-Driven Development
- **Organizations:** Panaversity, PIAIC, GIAIC
- **Status:** Ready for Implementation