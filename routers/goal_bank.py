
import psycopg
from fastapi import APIRouter, HTTPException
from psycopg.rows import dict_row

from config import CURRENT_TEACHER_ID
from models import GoalBankCreate, GoalBankUpdate

router = APIRouter(prefix="/goal-bank", tags=["goal-bank"])

# GET list bank goals (mine + stock)
# /goal-bank
@router.get("")
def list_bank_goals():
    with psycopg.connect("dbname=sped_hub", row_factory=dict_row) as conn:
        bank_goals = conn.execute(
            """
            SELECT * FROM goal_bank WHERE teacher_id = %s OR is_stock
            """,
            (CURRENT_TEACHER_ID,)
        ).fetchall()
    return bank_goals

# GET add view one bank goal
# /goal-bank/{goal_bank_id}
@router.get("/{goal_bank_id}")
def get_bank_goal(goal_bank_id: int):
    with psycopg.connect("dbname=sped_hub", row_factory=dict_row) as conn:
        bank_goal = conn.execute(
            """
            SELECT * FROM goal_bank WHERE goal_bank_id = %s AND (teacher_id = %s OR is_stock)
            """, (goal_bank_id, CURRENT_TEACHER_ID, )
    ).fetchone()
    if not bank_goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    return bank_goal

# POST add a goal to the bank (also used to save a student's goal)
# /goal-bank
@router.post("", status_code=201)
def create_bank_goal(new_goal: GoalBankCreate):
    with psycopg.connect("dbname=sped_hub", row_factory=dict_row) as conn:
        bank_goal = conn.execute(
            """
            INSERT INTO goal_bank (
                teacher_id,
                category_id,
                goal_text,
                is_stock
            )
            VALUES (%s, %s, %s, false)
            RETURNING *
            """,
            (CURRENT_TEACHER_ID, new_goal.category_id, new_goal.goal_text)
        ).fetchone()
    return bank_goal
        

# PATCH edit a bank goal (not stock goals)
# /goal-bank/{goal_bank_id}
@router.patch("/{goal_bank_id}")
def update_bank_goal(goal_bank_id: int, changes: GoalBankUpdate):
    with psycopg.connect("dbname=sped_hub", row_factory=dict_row) as conn:
        bank_goal = conn.execute(
            """
            UPDATE goal_bank
            SET 
                category_id = COALESCE(%s, category_id), 
                goal_text = COALESCE(%s, goal_text)
            WHERE goal_bank_id = %s AND teacher_id = %s
            RETURNING *
            """,
            (
                changes.category_id,
                changes.goal_text,
                goal_bank_id,
                CURRENT_TEACHER_ID
            ),
        ).fetchone()
    if not bank_goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    return bank_goal

# DELETE delete a bank goal (not stock goal)
# /goal-bank/{goal_bank_id}
@router.delete("/{goal_bank_id}", status_code=204)
def delete_bank_goal(goal_bank_id: int):
    with psycopg.connect("dbname=sped_hub", row_factory=dict_row) as conn:
        bank_goal = conn.execute(
            """
            DELETE
            FROM goal_bank 
            WHERE goal_bank_id = %s AND teacher_id = %s 
            RETURNING goal_bank_id
            """,
                            (goal_bank_id, CURRENT_TEACHER_ID),).fetchone()
    if not bank_goal:
        raise HTTPException(status_code=404, detail="Goal not found")