INSERT INTO users (username, email, password_hash, role, phone, skills, profile_picture) VALUES
('admin', 'admin@studentdashboard.dev', 'pbkdf2:sha256:260000$demo$placeholder', 'Project Lead', '+1 555 0100', 'Python, UX, Project Planning', 'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=120&q=80');

INSERT INTO projects (name, description, category, priority, start_date, end_date, status, faculty_guide, project_manager, team_members, progress) VALUES
('Smart Study Planner', 'A full-stack project dashboard for students to organize schedules and tasks.', 'Web App', 'High', '2026-07-01', '2026-09-30', 'In Progress', 'Dr. Elena Brooks', 'Ava Chen', 'Ava Chen, Noah Patel, Mina Rao', 72),
('Campus Events Portal', 'A portal to manage clubs, events, and volunteer signups.', 'Productivity', 'Medium', '2026-06-15', '2026-08-20', 'Completed', 'Prof. Marcus Hill', 'Noah Patel', 'Noah Patel, Mina Rao', 100);

INSERT INTO tasks (title, project_id, assignee, priority, status, deadline, estimated_hours, actual_hours, progress, comments, checklist, subtasks, history) VALUES
('Design onboarding flow', 1, 'Ava Chen', 'High', 'In Progress', '2026-07-30', 10, 8, 80, 'Need stakeholder approval', 'Wireframes, Review, Finalize', 'Create user flow, Review components', 'Created on 2026-07-11'),
('Prepare sprint report', 1, 'Mina Rao', 'Medium', 'Review', '2026-08-05', 6, 4, 65, 'Share with faculty guide', 'Prepare metrics, Summary', 'Review chart data', 'Created on 2026-07-12');

INSERT INTO team_members (name, email, phone, role, skills, attendance, task_allocation) VALUES
('Ava Chen', 'ava@demo.dev', '+1 555 0101', 'UI/UX Designer', 'Figma, Design Systems', 95, 'Onboarding Flow'),
('Noah Patel', 'noah@demo.dev', '+1 555 0102', 'Frontend Developer', 'React, JavaScript', 92, 'Dashboard Widgets'),
('Mina Rao', 'mina@demo.dev', '+1 555 0103', 'Backend Engineer', 'Flask, APIs', 89, 'Sprint Reporting');

INSERT INTO notifications (user_id, message, type) VALUES
(1, 'Deadline reminder: onboarding flow due tomorrow.', 'Deadline Reminder'),
(1, 'Task assigned: prepare sprint report.', 'Task Assigned');

INSERT INTO messages (sender, content) VALUES
('Ava', 'The UI review is ready for feedback.');

INSERT INTO reports (project_completion, task_completion, productivity_score, average_completion_time, pending_work) VALUES
(82.0, 74.0, 88.0, 5.4, 6.0);
