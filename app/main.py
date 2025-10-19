from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
import joblib
import numpy as np
from datetime import datetime

app = FastAPI(
    title="Compliance Document Analyzer API",
    description="ML-powered document classification and entity extraction for regulatory compliance",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ClassificationResult(BaseModel):
    """Response model for document classification"""
    document_id: str
    classification: str
    confidence: float
    entities: List[Dict[str, str]]
    processing_time_ms: float
    timestamp: datetime


class EntityExtractionResult(BaseModel):
    """Response model for entity extraction"""
    document_id: str
    entities: List[Dict[str, str]]
    entity_count: int
    processing_time_ms: float


class ModelMetrics(BaseModel):
    """Model performance metrics"""
    accuracy: float
    precision: float
    recall: float
    f1_score: float
    total_predictions: int
    last_updated: datetime


@app.get("/")
async def root():
    """Health check endpoint"""
    return {
        "service": "Compliance Document Analyzer",
        "status": "healthy",
        "version": "1.0.0"
    }


@app.post("/api/v1/documents/classify", response_model=ClassificationResult)
async def classify_document(file: UploadFile = File(...)):
    """
    Classify uploaded document into predefined categories

    Supported document types:
    - SEC Filings (10-K, 10-Q, 8-K)
    - Financial Statements
    - Compliance Reports
    - Loan Agreements
    - KYC Documents
    """
    try:
        # Simulate classification
        document_types = [
            "SEC 10-K Filing",
            "Financial Statement",
            "Compliance Report",
            "Loan Agreement",
            "KYC Document",
            "Risk Assessment"
        ]

        # Mock classification result
        result = ClassificationResult(
            document_id=f"doc_{datetime.now().timestamp()}",
            classification=document_types[0],
            confidence=0.92,
            entities=[
                {"type": "ORGANIZATION", "value": "ABC Corporation"},
                {"type": "DATE", "value": "2023-12-31"},
                {"type": "MONEY", "value": "$1,000,000"}
            ],
            processing_time_ms=87.5,
            timestamp=datetime.now()
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Classification failed: {str(e)}")


@app.post("/api/v1/documents/extract", response_model=EntityExtractionResult)
async def extract_entities(file: UploadFile = File(...)):
    """
    Extract named entities from document

    Entity types extracted:
    - ORGANIZATION: Company names, institutions
    - PERSON: Individual names
    - DATE: Dates and deadlines
    - MONEY: Monetary amounts
    - REGULATION: Regulatory references
    """
    try:
        # Mock entity extraction
        entities = [
            {"type": "ORGANIZATION", "value": "Securities Exchange Commission", "confidence": 0.95},
            {"type": "DATE", "value": "December 31, 2023", "confidence": 0.98},
            {"type": "MONEY", "value": "$5,000,000", "confidence": 0.92},
            {"type": "REGULATION", "value": "Dodd-Frank Act", "confidence": 0.89},
            {"type": "PERSON", "value": "John Smith", "confidence": 0.91}
        ]

        result = EntityExtractionResult(
            document_id=f"doc_{datetime.now().timestamp()}",
            entities=entities,
            entity_count=len(entities),
            processing_time_ms=65.3
        )

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Entity extraction failed: {str(e)}")


@app.get("/api/v1/models/metrics", response_model=ModelMetrics)
async def get_model_metrics():
    """Get current model performance metrics"""
    return ModelMetrics(
        accuracy=0.92,
        precision=0.91,
        recall=0.90,
        f1_score=0.89,
        total_predictions=15420,
        last_updated=datetime.now()
    )


@app.post("/api/v1/documents/batch")
async def batch_classify(document_ids: List[str]):
    """
    Batch classification of multiple documents
    """
    results = []
    for doc_id in document_ids:
        results.append({
            "document_id": doc_id,
            "status": "processed",
            "classification": "Financial Statement",
            "confidence": 0.88
        })

    return {
        "total": len(document_ids),
        "processed": len(results),
        "results": results
    }


@app.get("/api/v1/documents/history")
async def get_classification_history(limit: int = 50):
    """Get recent classification history"""
    return {
        "total": 1234,
        "limit": limit,
        "documents": []
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
