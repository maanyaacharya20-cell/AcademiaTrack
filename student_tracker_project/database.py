# database.py
import sqlite3
import hashlib
from typing import Optional, List, Tuple

DB_PATH = "students.db"

def get_conn():
    return sqlite3.connect(DB_PATH, check_same_thread=False)

def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

def create_tables():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT,
        role TEXT,
        student_id INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        phone TEXT,
        roll_no TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS attendance(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        date TEXT,
        status TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS marks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id INTEGER,
        subject TEXT,
        score INTEGER
    )
    """)

    conn.commit()
    conn.close()
    ensure_admin()

def ensure_admin():
    conn = get_conn()
    cur = conn.cursor()
    # default admin username: admin, password: admin123
    try:
        cur.execute("SELECT * FROM users WHERE username=?", ("admin",))
        if not cur.fetchone():
            cur.execute("INSERT INTO users(username,password,role,student_id) VALUES(?,?,?,?)",
                        ("admin", hash_password("admin123"), "admin", None))
            conn.commit()
    finally:
        conn.close()

# --- User functions ---
def verify_user(username: str, password: str) -> Optional[Tuple]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM users WHERE username=? AND password=?", (username, hash_password(password)))
    row = cur.fetchone()
    conn.close()
    return row

def create_student_user(username: str, password: str, student_id: int):
    conn = get_conn()
    cur = conn.cursor()
    try:
        cur.execute("INSERT INTO users(username,password,role,student_id) VALUES(?,?,?,?)",
                    (username, hash_password(password), "student", student_id))
        conn.commit()
    except sqlite3.IntegrityError:
        # username already exists
        pass
    conn.close()

# --- Student CRUD ---
def add_student(name: str, email: str, phone: str, roll_no: str, username: str=None, password: str=None) -> int:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO students(name,email,phone,roll_no) VALUES(?,?,?,?)", (name,email,phone,roll_no))
    student_id = cur.lastrowid
    conn.commit()
    conn.close()
    # create user for this student if username provided; else default username=roll_no
    if username is None:
        username = roll_no or f"student{student_id}"
    if password is None:
        password = "student123"
    create_student_user(username, password, student_id)
    return student_id

def update_student(student_id: int, name: str, email: str, phone: str, roll_no: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("UPDATE students SET name=?, email=?, phone=?, roll_no=? WHERE id=?", (name,email,phone,roll_no,student_id))
    conn.commit()
    conn.close()

def delete_student(student_id: int):
    conn = get_conn()
    cur = conn.cursor()
    # delete user entry linked to this student
    cur.execute("DELETE FROM users WHERE student_id=?", (student_id,))
    cur.execute("DELETE FROM marks WHERE student_id=?", (student_id,))
    cur.execute("DELETE FROM attendance WHERE student_id=?", (student_id,))
    cur.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()

def get_all_students() -> List[Tuple]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students ORDER BY id")
    rows = cur.fetchall()
    conn.close()
    return rows

def get_student_by_id(student_id: int) -> Optional[Tuple]:
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT * FROM students WHERE id=?", (student_id,))
    row = cur.fetchone()
    conn.close()
    return row

# --- Attendance & Marks ---
def add_attendance(student_id: int, date: str, status: str):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO attendance(student_id,date,status) VALUES(?,?,?)", (student_id,date,status))
    conn.commit()
    conn.close()

def get_attendance(student_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT date,status FROM attendance WHERE student_id=? ORDER BY date DESC", (student_id,))
    rows = cur.fetchall()
    conn.close()
    return rows

def add_mark(student_id: int, subject: str, score: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO marks(student_id,subject,score) VALUES(?,?,?)", (student_id,subject,score))
    conn.commit()
    conn.close()

def get_marks(student_id: int):
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT subject,score FROM marks WHERE student_id=? ORDER BY id DESC", (student_id,))
    rows = cur.fetchall()
    conn.close()
    return rows
