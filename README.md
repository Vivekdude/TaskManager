# Task Manager - Kanban Board

A Trello-like task management application built with **FastAPI** and **React**. Features drag-and-drop boards, team collaboration, and project organization.

## Features

- 📋 **Kanban Boards** - Drag-and-drop task management
- 👥 **Team Collaboration** - Invite members to projects
- 🏷️ **Labels & Priorities** - Organize tasks effectively
- 📅 **Due Dates** - Track deadlines
- 💬 **Comments** - Discuss tasks with team
- 🔐 **Authentication** - Secure user accounts

## Tech Stack

### Backend
- **FastAPI** - Python async framework
- **SQLAlchemy** - Async ORM
- **SQLite** - Database
- **JWT** - Authentication

### Frontend
- **React 18** - UI library
- **TypeScript** - Type safety
- **React DnD** - Drag and drop
- **Tailwind CSS** - Styling

## API Endpoints

### Auth
- `POST /api/auth/register` - Register
- `POST /api/auth/login` - Login
- `GET /api/auth/me` - Current user

### Projects
- `GET /api/projects/` - List projects
- `GET /api/projects/{id}` - Get project with boards
- `POST /api/projects/` - Create project
- `DELETE /api/projects/{id}` - Delete project
- `POST /api/projects/{id}/members/{user_id}` - Add member

### Tasks
- `GET /api/tasks/board/{board_id}` - Get tasks by board
- `POST /api/tasks/` - Create task
- `PUT /api/tasks/{id}` - Update task
- `DELETE /api/tasks/{id}` - Delete task
- `POST /api/tasks/{id}/move` - Move task (drag-drop)
- `POST /api/tasks/{id}/assign/{user_id}` - Assign user

## Getting Started

```bash
cd backend
python -m venv venv && venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## Author

**Vivek Shukla** - Full Stack Developer
