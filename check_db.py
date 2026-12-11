import sqlite3
from main import app
from database import db
from models import Role, UserRole
from werkzeug.security import generate_password_hash

connection = sqlite3.connect("instance/quiz.db")
cursor = connection.cursor()

cursor.execute("""
    SELECT name FROM sqlite_master
    WHERE type='table'
    ORDER BY name
""")

tables = cursor.fetchall()

print("\nQUIZ DATABASE TABLES:\n")

for table in tables:
    print(table[0])

print("\nTotal tables:", len(tables))

connection.close()

from main import app
from models import Role

with app.app_context():
    roles = Role.query.all()

    print("AVAILABLE ROLES:")

    for role in roles:
        print(role.role_id, role.role_name)
        print("\nUSER ROLE ASSIGNMENTS:\n")
    assignments = UserRole.query.all()

    if assignments:
        for item in assignments:
            print("User ID:", item.user_id)
            print("Role ID:", item.role_id)
    else:
        print("No user-role assignments yet.")