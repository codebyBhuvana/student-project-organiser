# Student Project Management Dashboard

A polished Flask + MySQL student project management dashboard built to look like a modern SaaS tool for portfolio use.

## Features
- Student registration, login, forgot password, logout, and profile-ready layout
- Dashboard with animated statistics cards and recent activity
- Project management with create/edit/archive/search/filter flows
- Task management with priority, status, comments, checklist, and subtasks
- Kanban board, calendar, team management, messages, reports, and settings
- Dark/light mode support and responsive UI
- Chart.js-powered reports and a modern glassmorphism style

## Tech Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Flask
- Database: SQLite by default, MySQL-ready schema included
- Authentication: Flask-Login
- Charts: Chart.js
- Icons: Font Awesome

## Setup
1. Install dependencies:
   pip install -r requirements.txt
2. Run the app:
   python run.py
3. Open http://127.0.0.1:5000

## Database
- SQLite is used by default for a zero-config local setup.
- For MySQL, set environment variables and use schema_mysql.sql.

## Folder Structure
- app/ - Flask application package
- app/templates/ - HTML templates
- app/static/ - CSS and JS assets
- run.py - application entry point
- schema_mysql.sql - MySQL schema

## Notes
The app is intentionally designed to be easy to extend for portfolio demonstrations, internships, or coursework.
