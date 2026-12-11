from database import db
from datetime import datetime


# 1. USER TABLE
class User(db.Model):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    status = db.Column(db.String(20), default='active')


# 2. ROLE TABLE
class Role(db.Model):
    __tablename__ = 'roles'

    role_id = db.Column(db.Integer, primary_key=True)
    role_name = db.Column(db.String(30), unique=True, nullable=False)


# 3. USER ROLE TABLE
class UserRole(db.Model):
    __tablename__ = 'user_roles'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'),
                        nullable=False)
    role_id = db.Column(db.Integer, db.ForeignKey('roles.role_id'),
                        nullable=False)

    __table_args__ = (
        db.UniqueConstraint('user_id', 'role_id'),
    )


# 4. STUDENT TABLE
class Student(db.Model):
    __tablename__ = 'students'

    student_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'),
                        unique=True, nullable=False)
    student_name = db.Column(db.String(100), nullable=False)
    class_name = db.Column(db.String(50))
    phone_number = db.Column(db.String(15))


# 5. TEACHER TABLE
class Teacher(db.Model):
    __tablename__ = 'teachers'

    teacher_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'),
                        unique=True, nullable=False)
    teacher_name = db.Column(db.String(100), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.subject_id'))


# 6. SUBJECT TABLE
class Subject(db.Model):
    __tablename__ = 'subjects'

    subject_id = db.Column(db.Integer, primary_key=True)
    subject_name = db.Column(db.String(100), unique=True, nullable=False)


# 7. QUIZ TABLE
class Quiz(db.Model):
    __tablename__ = 'quizzes'

    quiz_id = db.Column(db.Integer, primary_key=True)
    quiz_title = db.Column(db.String(150), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subjects.subject_id'))
    created_by = db.Column(db.Integer, db.ForeignKey('users.user_id'))
    duration = db.Column(db.Integer)
    total_marks = db.Column(db.Integer)
    status = db.Column(db.String(20), default='draft')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


# 8. QUESTION TABLE
class Question(db.Model):
    __tablename__ = 'questions'

    question_id = db.Column(db.Integer, primary_key=True)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quizzes.quiz_id'),
                        nullable=False)
    question_text = db.Column(db.Text, nullable=False)
    option_a = db.Column(db.String(255), nullable=False)
    option_b = db.Column(db.String(255), nullable=False)
    option_c = db.Column(db.String(255), nullable=False)
    option_d = db.Column(db.String(255), nullable=False)
    correct_option = db.Column(db.String(1), nullable=False)
    marks = db.Column(db.Integer, default=1)


# 9. QUIZ ATTEMPT TABLE
class QuizAttempt(db.Model):
    __tablename__ = 'quiz_attempts'

    attempt_id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('students.student_id'),
                           nullable=False)
    quiz_id = db.Column(db.Integer, db.ForeignKey('quizzes.quiz_id'),
                        nullable=False)
    score = db.Column(db.Integer, default=0)
    status = db.Column(db.String(20), default='in_progress')
    started_at = db.Column(db.DateTime, default=datetime.utcnow)
    submitted_at = db.Column(db.DateTime)


# 10. STUDENT ANSWER TABLE
class StudentAnswer(db.Model):
    __tablename__ = 'student_answers'

    answer_id = db.Column(db.Integer, primary_key=True)
    attempt_id = db.Column(db.Integer,
                           db.ForeignKey('quiz_attempts.attempt_id'),
                           nullable=False)
    question_id = db.Column(db.Integer,
                            db.ForeignKey('questions.question_id'),
                            nullable=False)
    selected_option = db.Column(db.String(1))
    is_correct = db.Column(db.Boolean, default=False)

    __table_args__ = (
        db.UniqueConstraint('attempt_id', 'question_id'),
    )