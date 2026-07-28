# ER Diagram

```text
Users
- id (PK)
- username
- email
- password_hash
- role
- phone
- skills
- profile_picture

Projects
- id (PK)
- name
- description
- category
- priority
- start_date
- end_date
- status
- faculty_guide
- project_manager
- team_members
- progress
- archived

Tasks
- id (PK)
- title
- project_id (FK -> Projects.id)
- assignee
- priority
- status
- deadline
- estimated_hours
- actual_hours
- progress
- comments
- checklist
- subtasks
- history

TeamMembers
- id (PK)
- name
- email
- phone
- role
- skills
- attendance
- task_allocation

Notifications
- id (PK)
- user_id
- message
- type
- is_read

Messages
- id (PK)
- sender
- content

Reports
- id (PK)
- project_completion
- task_completion
- productivity_score
- average_completion_time
- pending_work
```
