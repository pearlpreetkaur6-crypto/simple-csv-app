from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import csv
import io

app = FastAPI()

# Allow React frontend to communicate
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage
data_db = []

def parse_csv(contents: bytes):
    """Helper method to turn raw CSV into JSON records"""
    text = contents.decode('utf-8')
    reader = csv.DictReader(io.StringIO(text))
    return list(reader)

@app.get("/users")
def get_users():
    return data_db

@app.post("/upload")
async def upload_csv(file: UploadFile = File(...)):
    global data_db
    if not file.filename.endswith('.csv'):
        raise HTTPException(status_code=400, detail="Only CSV files allowed")
    
    contents = await file.read()
    data_db = parse_csv(contents)
    
    # --- PRINT TO TERMINAL ---
    print("\n--- NEW CSV UPLOADED ---")
    print(data_db)
    print("------------------------\n")
    
    return {"message": "Success", "data": data_db}

@app.delete("/users/{user_id}")
def delete_user(user_id: str):
    global data_db
    data_db = [u for u in data_db if u["id"] != user_id]
    
    # --- PRINT TO TERMINAL ---
    print(f"\n[DELETED] User ID: {user_id}")
    print("Remaining Users:", data_db)
    print("------------------------\n")
    
    return {"message": "Deleted"}