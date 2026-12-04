
import psycopg
from fastapi import APIRouter, HTTPException
from psycopg.rows import dict_row

from config import CURRENT_TEACHER_ID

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
def get_goal(goal_bank_id: int):
    with psycopg.connect("dbname=sped_hub", row_factory=dict_row) as conn:
        goal = conn.execute(
            """
            SELECT * FROM goal_bank WHERE teacher_id = %s OR goal_bank_id = %s
            """, (CURRENT_TEACHER_ID, goal_bank_id)
).fetchone()
    if not goal:
        raise HTTPException(status_code=404, detail="Goal not found")
    
    return goal

# POST add a goal to the bank (also used to save a student's goal)
# /goal-bank

# PATCH edit a bank goal (not stock goals)
# /goal-bank/{goal_bank_id}

# DELETE delete a bank goal (not stock goal)
# /goal-bank/{goal_bank_id}