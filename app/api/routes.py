from fastapi import APIRouter,UploadFile,File, HTTPException
from pydantic import BaseModel
from rag_pipeline import adaptive_rag_pipeline
from indexing_pipeline import run_indexing_pipeline
from typing import List
import os
import uuid

class QueryRequest(BaseModel):
    query: str

router = APIRouter()

@router.get("/")
def hello():
    return {
        'result':"hello"
    }

@router.post("/rag/query")
def query_rag(req: QueryRequest):
    return adaptive_rag_pipeline(req.query)

@router.post("/rag/upload")
async def upload_documents(files: List[UploadFile] = File(...)):
    
    UPLOAD_DIR = "data"

    saved_file_paths = []
    
    # ✅ Create folder if it doesn't exist (no error if it exists)
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    for file in files:

        # ✅ Validate each file
        if file.content_type != "application/pdf":
            raise HTTPException(
                status_code=400,
                detail=f"{file.filename} is not a PDF"
            )

        unique_filename = f"{uuid.uuid4()}_{file.filename}"
        file_path = os.path.join(UPLOAD_DIR, unique_filename)

        try:
            # ✅ Read file
            contents = await file.read()

            # ✅ Save file
            with open(file_path, "wb") as f:
                f.write(contents)

            saved_file_paths.append(file_path)

        except Exception:
            raise HTTPException(
                status_code=500,
                detail=f"Error saving file {file.filename}"
            )

        finally:
            await file.close()

    # ✅ Run indexing for all files
    for path in saved_file_paths:
        run_indexing_pipeline(path)

    return {
        "message": "All files ingested successfully",
        "files": saved_file_paths
    }    