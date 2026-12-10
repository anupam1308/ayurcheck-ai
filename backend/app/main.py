
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.services.similarity import compare_with_corpus


app = FastAPI(
    title="AyurCheck AI",
    description="Ayurvedic Research Similarity Detection System",
    version="1.0.0"
)


# Request data structure
class AnalysisRequest(BaseModel):
    submitted_text: str


@app.get("/")
def home():
    return {
        "message": "Welcome to AyurCheck AI",
        "status": "running"
    }


@app.get("/api/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/api/analyze")
def analyze_text(request: AnalysisRequest):

    # Validate submitted text
    if not request.submitted_text.strip():
        raise HTTPException(
            status_code=400,
            detail="Submitted text cannot be empty"
        )

    # Compare submitted text against the reference corpus
    results = compare_with_corpus(request.submitted_text)

    return {
        "message": "Analysis completed",
        "total_sentences": len(results),
        "results": results
    }
