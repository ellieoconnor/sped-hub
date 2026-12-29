from fastapi import APIRouter, HTTPException
from psycopg import errors, sql

from config import CURRENT_TEACHER_ID
from db import get_conn
from models import StudentCreate, StudentUpdate

router = APIRouter(prefix="/students", tags=["students"])

# GET all students for a teacher
# TODO EO: Where will the teacher id come from? need dynamic teacher id; When login exists, the server reads the logged-in teacher's id from their session cookie. It shouldn't come from the URL bc then anyone could type another number and see someone else's students. (answers the question: how do you stop one teacher from seeing another teacher's students?)

@router.get("")
def list_students():
    with get_conn() as conn:
        students = conn.execute("SELECT * FROM students WHERE teacher_id = %s", (CURRENT_TEACHER_ID,)).fetchall()
    return students

# One student (GET /students/{id}).
@router.get("/{student_id}")
def get_student(student_id: int):
    with get_conn() as conn:
        student = conn.execute("SELECT * FROM students WHERE teacher_id= %s AND student_id=%s", (CURRENT_TEACHER_ID, student_id),).fetchone()
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return student

# POST Add a student (POST /students)
@router.post("", status_code=201)
def create_student(new_student: StudentCreate):
    with get_conn() as conn:
        student = conn.execute(
            """
            INSERT INTO students (
                teacher_id, 
                first_name, 
                last_name, 
                grade_level, 
                birth_date, 
                accommodations, 
                last_iep_date, 
                next_iep_date
            ) 
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s) 
            RETURNING *
            """,
            (
                CURRENT_TEACHER_ID, 
                new_student.first_name, 
                new_student.last_name, 
                new_student.grade_level, 
                new_student.birth_date, 
                new_student.accommodations, 
                new_student.last_iep_date, 
                new_student.next_iep_date
            ),
            ).fetchone()
    return student

# DELETE one student
@router.delete("/{student_id}", status_code=204)
def delete_student(student_id: int):
    try:
        with get_conn() as conn:
            student = conn.execute("""
            DELETE FROM students WHERE student_id = %s AND teacher_id = %s RETURNING student_id
            """, (student_id, CURRENT_TEACHER_ID),).fetchone()
    except errors.ForeignKeyViolation:
        raise HTTPException(status_code=409, detail="Student has records linked to them and can't be deleted")
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

# PATCH to update one student
@router.patch("/{student_id}")
def update_student(student_id: int, changes: StudentUpdate):
    sent = changes.model_dump(exclude_unset=True)
    if not sent:
        raise HTTPException(status_code=400, detail="No fields to update")
    set_list = sql.SQL(", ").join(sql.SQL("{} = %s").format(sql.Identifier(col)) for col in sent)
    try:
        with get_conn() as conn:
            student = conn.execute(
                sql.SQL("""
                UPDATE students 
                SET {} 
                WHERE student_id = %s AND teacher_id = %s RETURNING *
                """).format(set_list), 
                [*sent.values(), student_id, CURRENT_TEACHER_ID],
            ).fetchone()
    except errors.NotNullViolation:
        raise HTTPException(status_code=400, detail="Required field cannot be empty")

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")
    return student