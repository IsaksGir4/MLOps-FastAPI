from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
import boto3
import json
import uuid
import os

app = FastAPI()

BUCKET_NAME = "user-345-smm-eia-so"

s3 = boto3.client("s3")


class Person(BaseModel):
    name: str
    age: int
    email: EmailStr

@app.post("/insert")
def insert_person(person: Person):
    try:
        data = person.dict()
        data["id"] = str(uuid.uuid4())

        filename = f"person_{data['id']}.json"
        with open(filename, "w") as f:
            json.dump(data, f)

        s3.upload_file(filename, BUCKET_NAME, filename)

        response = s3.list_objects_v2(Bucket=BUCKET_NAME)
        count = response.get("KeyCount", 0)

        os.remove(filename)

        return {
            "message": "File uploaded successfully",
            "file": filename,
            "total_files_in_bucket": count
        }

    except Exception as e:
        return {"error": str(e)}
