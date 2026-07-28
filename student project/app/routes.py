from flask import Blueprint, redirect, render_template, request, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user

from app.database import (
    create_project,
    create_task,
    create_user,
    fetch_messages,
    fetch_notifications,
    fetch_projects,
    fetch_reports,
    fetch_tasks,
    fetch_team_members,
    get_user_by_email,
    get_user_by_id,
    update_password,
    update_profile,
    update_project,
    archive_project,
    update_task_status,
    suggest_priority,
    verify_password,
)
from app import login_manager

main = Blueprint('main', __name__)


@login_manager.user_loader
def load_user(user_id):
    return get_user_by_id(int(user_id))


@main.route('/')
def index():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    return render_template('login.html')


@main.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        if not username or not email or not password:
            flash('Please complete all fields.', 'danger')
            return redirect(url_for('main.register'))
        if get_user_by_email(email):
            flash('Email already exists.', 'danger')
            return redirect(url_for('main.register'))
        create_user(username, email, password)
        flash('Registration successful. Please log in.', 'success')
        return redirect(url_for('main.login'))
    return render_template('register.html')


@main.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        user = get_user_by_email(email)
        if user and verify_password(user.password_hash, password):
            login_user(user)
            flash('Welcome back!', 'success')
            return redirect(url_for('main.dashboard'))
        flash('Invalid email or password.', 'danger')
    return render_template('login.html')


@main.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form.get('email', '').strip()
        if not email:
            flash('Please provide an email.', 'danger')
            return redirect(url_for('main.forgot_password'))
        if get_user_by_email(email):
            update_password(email, 'Password123!')
            flash('Password reset to Password123! for demo purposes.', 'info')
        else:
            flash('No account found for that email.', 'warning')
        return redirect(url_for('main.login'))
    return render_template('forgot_password.html')


@main.route('/dashboard')
@login_required
def dashboard():
    projects = fetch_projects()
    tasks = fetch_tasks()
    members = fetch_team_members()
    notifications = fetch_notifications()
    messages = fetch_messages()
    report = fetch_reports()

    active_projects = sum(1 for project in projects if project['status'] == 'In Progress')
    completed_projects = sum(1 for project in projects if project['status'] == 'Completed')
    pending_tasks = sum(1 for task in tasks if task['status'] != 'Completed')
    overdue_tasks = sum(1 for task in tasks if task['status'] != 'Completed' and task['deadline'] and task['deadline'] < '2026-07-28')
    upcoming_deadlines = [task for task in tasks if task['deadline']][:3]

    return render_template(
        'dashboard.html',
        current_user=current_user,
        projects=projects,
        tasks=tasks,
        members=members,
        notifications=notifications,
        messages=messages,
        report=report,
        active_projects=active_projects,
        completed_projects=completed_projects,
        pending_tasks=pending_tasks,
        overdue_tasks=overdue_tasks,
        upcoming_deadlines=upcoming_deadlines,
    )


@main.route('/projects', methods=['GET', 'POST'])
@login_required
def projects():
    if request.method == 'POST':
        payload = {
            'name': request.form.get('name', '').strip(),
            'description': request.form.get('description', '').strip(),
            'category': request.form.get('category', '').strip(),
            'priority': request.form.get('priority', '').strip(),
            'start_date': request.form.get('start_date', '').strip(),
            'end_date': request.form.get('end_date', '').strip(),
            'status': request.form.get('status', '').strip(),
            'faculty_guide': request.form.get('faculty_guide', '').strip(),
            'project_manager': request.form.get('project_manager', '').strip(),
            'team_members': request.form.get('team_members', '').strip(),
            'progress': int(request.form.get('progress', 0) or 0),
        }
        create_project(payload)
        flash('Project created successfully.', 'success')
        return redirect(url_for('main.projects'))

    projects = fetch_projects()
    return render_template('projects.html', projects=projects, current_user=current_user)


@main.route('/tasks', methods=['GET', 'POST'])
@login_required
def tasks():
    if request.method == 'POST':
        payload = {
            'title': request.form.get('title', '').strip(),
            'project_id': int(request.form.get('project_id', 0) or 0),
            'assignee': request.form.get('assignee', '').strip(),
            'priority': request.form.get('priority', '').strip(),
            'status': request.form.get('status', '').strip(),
            'deadline': request.form.get('deadline', '').strip(),
            'estimated_hours': float(request.form.get('estimated_hours', 0) or 0),
            'actual_hours': float(request.form.get('actual_hours', 0) or 0),
            'progress': int(request.form.get('progress', 0) or 0),
            'comments': request.form.get('comments', '').strip(),
            'checklist': request.form.get('checklist', '').strip(),
            'subtasks': request.form.get('subtasks', '').strip(),
            'history': request.form.get('history', '').strip(),
        }
        payload['priority'] = payload['priority'] or suggest_priority(payload['deadline'], payload['status'])
        create_task(payload)
        flash('Task created successfully.', 'success')
        return redirect(url_for('main.tasks'))

    projects = fetch_projects()
    tasks = fetch_tasks()
    return render_template('tasks.html', projects=projects, tasks=tasks, current_user=current_user)


@main.route('/kanban', methods=['GET'])
@login_required
def kanban():
    tasks = fetch_tasks()
    return render_template('kanban.html', tasks=tasks, current_user=current_user)


@main.route('/calendar')
@login_required
def calendar():
    tasks = fetch_tasks()
    return render_template('calendar.html', tasks=tasks, current_user=current_user)


@main.route('/team')
@login_required
def team():
    members = fetch_team_members()
    return render_template('team.html', members=members, current_user=current_user)


@main.route('/messages')
@login_required
def messages():
    messages = fetch_messages()
    return render_template('messages.html', messages=messages, current_user=current_user)


@main.route('/reports')
@login_required
def reports():
    report = fetch_reports()
    projects = fetch_projects()
    tasks = fetch_tasks()
    return render_template('reports.html', report=report, projects=projects, tasks=tasks, current_user=current_user)


@main.route('/settings', methods=['GET', 'POST'])
@login_required
def settings():
    if request.method == 'POST':
        payload = {
            'username': request.form.get('username', '').strip(),
            'email': request.form.get('email', '').strip(),
            'phone': request.form.get('phone', '').strip(),
            'skills': request.form.get('skills', '').strip(),
            'profile_picture': request.form.get('profile_picture', '').strip(),
        }
        update_profile(current_user.id, payload)
        flash('Profile updated successfully.', 'success')
        return redirect(url_for('main.settings'))
    return render_template('settings.html', current_user=current_user)


@main.route('/search')
@login_required
def search():
    query = request.args.get('q', '').strip().lower()
    projects = fetch_projects()
    tasks = fetch_tasks()
    members = fetch_team_members()
    results = []
    if query:
        for item in projects:
            if query in str(item['name']).lower() or query in str(item['category']).lower() or query in str(item['priority']).lower():
                results.append(('Project', item))
        for item in tasks:
            if query in str(item['title']).lower() or query in str(item['assignee']).lower() or query in str(item['priority']).lower():
                results.append(('Task', item))
        for item in members:
            if query in str(item['name']).lower() or query in str(item['skills']).lower() or query in str(item['role']).lower():
                results.append(('Member', item))
    return render_template('search.html', current_user=current_user, results=results, query=query)


@main.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('main.login'))


@main.route('/project/<int:project_id>/edit', methods=['GET', 'POST'])
@login_required
def edit_project(project_id):
    if request.method == 'POST':
        payload = {
            'name': request.form.get('name', '').strip(),
            'description': request.form.get('description', '').strip(),
            'category': request.form.get('category', '').strip(),
            'priority': request.form.get('priority', '').strip(),
            'start_date': request.form.get('start_date', '').strip(),
            'end_date': request.form.get('end_date', '').strip(),
            'status': request.form.get('status', '').strip(),
            'faculty_guide': request.form.get('faculty_guide', '').strip(),
            'project_manager': request.form.get('project_manager', '').strip(),
            'team_members': request.form.get('team_members', '').strip(),
            'progress': int(request.form.get('progress', 0) or 0),
        }
        update_project(project_id, payload)
        flash('Project updated successfully.', 'success')
        return redirect(url_for('main.projects'))
    return redirect(url_for('main.projects'))


@main.route('/project/<int:project_id>/archive', methods=['POST'])
@login_required
def archive_project_route(project_id):
    archive_project(project_id)
    flash('Project archived.', 'info')
    return redirect(url_for('main.projects'))


@main.route('/task/<int:task_id>/status', methods=['POST'])
@login_required
def update_task_status_route(task_id):
    status = request.form.get('status', 'To Do')
    update_task_status(task_id, status)
    return redirect(url_for('main.kanban'))
