import psycopg
from psycopg.rows import dict_row

from config import CONNECTION_STRING, CURRENT_TEACHER_ID


def get_conn():
    return psycopg.connect(CONNECTION_STRING, row_factory=dict_row)