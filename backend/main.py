from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import csv
import io

app = FastAPI()

# Enable CORS for frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global in-memory storage for uploaded users
db_users = []


@app.get("/users")
async def get_users():
    """Retrieve the current list of users."""
    return db_users


@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    global db_users

    # 1. File extension validation
    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Invalid file extension. Only .csv files are allowed.",
        )

    content = await file.read()

    # 2. Empty file validation
    if len(content) == 0:
        raise HTTPException(
            status_code=400, detail="Uploaded CSV file is empty."
        )

    # 3. UTF-8 decode & malformed binary data validation
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="File encoding error. File must be valid UTF-8 CSV.",
        )

    # 4. Parse CSV content
    reader = csv.DictReader(io.StringIO(text))
    db_users = [row for row in reader]

    return {"data": db_users, "users": db_users}


@app.delete("/users/{user_id}")
async def delete_user(user_id: str):
    global db_users

    # Check if user exists
    user_exists = any(u.get("id") == user_id for u in db_users)
    if not user_exists:
        raise HTTPException(status_code=404, detail="User does not exist")

    db_users = [u for u in db_users if u.get("id") != user_id]
    return {"message": "User deleted", "data": db_users}