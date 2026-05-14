from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
import os
from pathlib import Path

# Initialize FastAPI app
app = FastAPI(
    title="Hibert API",
    description="RAG + Agent System for Document Q&A",
    version="0.1.0"
)

# CORS middleware for frontend communication
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data directory for storing uploaded documents
DATA_DIR = Path("./data")
DATA_DIR.mkdir(exist_ok=True)

# ============================================================================
# Data Models
# ============================================================================

class QueryRequest(BaseModel):
    """Request model for document queries"""
    question: str
    num_results: Optional[int] = 3
    filters: Optional[dict] = None

class QueryResponse(BaseModel):
    """Response model for document queries"""
    answer: str
    sources: List[str]
    confidence: float

class UploadResponse(BaseModel):
    """Response model for document upload"""
    filename: str
    status: str
    message: str

# ============================================================================
# Health Check
# ============================================================================

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {
        "status": "ok",
        "service": "Hibert API",
        "version": "0.1.0"
    }

# ============================================================================
# Document Management Endpoints
# ============================================================================

@app.post("/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a document for indexing.
    
    Supported formats: PDF, TXT, DOCX, MD
    
    Returns:
        UploadResponse: Status of the upload
    """
    try:
        # Validate file
        if not file.filename:
            raise HTTPException(status_code=400, detail="No file selected")
        
        # Save file to data directory
        file_path = DATA_DIR / file.filename
        
        with open(file_path, "wb") as buffer:
            contents = await file.read()
            buffer.write(contents)
        
        # TODO: Implement document processing and indexing
        # This will:
        # 1. Parse the document
        # 2. Split into chunks
        # 3. Generate embeddings
        # 4. Store in vector DB (Chroma)
        
        return UploadResponse(
            filename=file.filename,
            status="pending",
            message="File received. Processing will be implemented in next phase."
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/documents")
async def list_documents():
    """
    List all uploaded documents.
    
    Returns:
        List of document metadata
    """
    try:
        documents = []
        
        # TODO: Implement document listing from vector DB
        # This will retrieve metadata about indexed documents
        
        return {
            "documents": documents,
            "count": len(documents)
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/documents/{filename}")
async def delete_document(filename: str):
    """
    Delete a document.
    
    Args:
        filename: Name of the document to delete
    
    Returns:
        Status of deletion
    """
    try:
        # TODO: Implement document deletion
        # This will:
        # 1. Remove embeddings from vector DB
        # 2. Remove file from storage
        
        return {
            "status": "deleted",
            "filename": filename,
            "message": "Document deletion will be implemented in next phase."
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# RAG Query Endpoints
# ============================================================================

@app.post("/query", response_model=QueryResponse)
async def query_documents(request: QueryRequest):
    """
    Query documents using RAG (Retrieval-Augmented Generation).
    
    Args:
        request: QueryRequest containing the question and parameters
    
    Returns:
        QueryResponse: Answer with sources and confidence
    """
    try:
        # TODO: Implement RAG pipeline
        # This will:
        # 1. Embed the user question
        # 2. Retrieve relevant document chunks from Chroma
        # 3. Build a prompt with retrieved context
        # 4. Call LLM to generate answer
        # 5. Extract sources from retrieved chunks
        
        return QueryResponse(
            answer="RAG functionality will be implemented in the next phase.",
            sources=[],
            confidence=0.0
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# Agent Query Endpoints (Phase 2)
# ============================================================================

@app.post("/agent-query")
async def agent_query(request: QueryRequest):
    """
    Query documents using an AI Agent with tool use.
    
    This endpoint will be implemented in Phase 2.
    
    Args:
        request: QueryRequest containing the question and parameters
    
    Returns:
        Extended response including reasoning steps
    """
    try:
        # TODO: Implement agent orchestration (Phase 2)
        # This will:
        # 1. Parse and plan the query
        # 2. Select and execute tools
        # 3. Synthesize results
        # 4. Return answer with reasoning trace
        
        return {
            "answer": "Agent functionality will be implemented in Phase 2.",
            "reasoning": [],
            "tools_used": [],
            "sources": [],
            "confidence": 0.0
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# Utility Endpoints
# ============================================================================

@app.post("/index-stats")
async def index_stats():
    """
    Get statistics about the vector index.
    
    Returns:
        Statistics including number of documents and chunks indexed
    """
    try:
        # TODO: Implement index statistics
        
        return {
            "total_documents": 0,
            "total_chunks": 0,
            "index_size_mb": 0.0,
            "last_updated": None
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# ============================================================================
# Root endpoint
# ============================================================================

@app.get("/")
def root():
    """Root endpoint"""
    return {
        "service": "Hibert API",
        "version": "0.1.0",
        "docs": "/docs",
        "health": "/health"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
