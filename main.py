from fastapi import FastAPI

from routers import categories, goal_bank, goals, scores, students

app = FastAPI()

# Define the endpoint and return the dictionary
@app.get("/")
def read_root():
    return {"message": "hello"}

# Student endpoints
app.include_router(students.router)
# Goals endpoints
app.include_router(goals.router)
# Scores endpoints
app.include_router(scores.router)
# Goal Categories endpoints
app.include_router(categories.router)
# Goal Bank endpoints
app.include_router(goal_bank.router)