import json, os
from pathlib import Path
from fastapi import HTTPException

DATA_DIR = Path(__file__).resolve().parents[2] / "data" # <project root>/data, wherever the API is started from

def load(filename: str, default):
    path = DATA_DIR / filename
    if not path.exists(): # First run: nothing saved yet
        return default
    with open(path, encoding="utf-8") as file:
        return json.load(file) # A corrupted file raises an error and the API doesn't start, instead of overwriting the data

def save(filename: str, data):
    path = DATA_DIR / filename
    temp_path = path.with_suffix(".tmp")
    try:
        DATA_DIR.mkdir(exist_ok=True)
        with open(temp_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=2, ensure_ascii=False)
        os.replace(temp_path, path) # Write to a temp file and then replace: the original file is never left half written
    except OSError:
        raise HTTPException(status_code=500, detail="Data could not be saved")
