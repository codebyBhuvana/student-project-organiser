# API Documentation

## Authentication
- POST /register — create a student account
- POST /login — sign in
- POST /forgot-password — reset a demo password
- GET /logout — sign out

## Pages
- GET /dashboard — main analytics dashboard
- GET /projects — project CRUD page
- GET /tasks — task management page
- GET /kanban — drag-and-drop task board
- GET /calendar — monthly planning calendar
- GET /team — team directory
- GET /messages — simple team messages feed
- GET /reports — report and chart page
- GET /settings — profile and preferences page
- GET /search — global search page

## Notes
The app uses Flask routes and SQLite/MySQL-backed database helpers to keep the project easy to extend.
