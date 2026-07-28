# Deployment Guide

## Local Development
1. Install Python 3.13+
2. Install dependencies: pip install -r requirements.txt
3. Run: python run.py
4. Open: http://127.0.0.1:5000

## MySQL Deployment
1. Create a MySQL database.
2. Import schema_mysql.sql.
3. Set environment variables:
   - MYSQL_HOST
   - MYSQL_USER
   - MYSQL_PASSWORD
   - MYSQL_DB
   - SECRET_KEY
4. Restart the Flask app.

## Production Notes
- Use a production WSGI server such as Gunicorn.
- Place the app behind Nginx or a reverse proxy.
- Store secrets using environment variables.
