from fastapi import APIRouter

from db import get_conn

router = APIRouter(prefix="/goal-categories", tags=["goal-categories"])

# GET all goal categories
@router.get("")
def list_goal_categories():
    with get_conn() as conn:
        categories = conn.execute(
            """
            SELECT * 
            FROM goal_categories 
            ORDER BY category_id ASC
            """
        ).fetchall()
    return categories